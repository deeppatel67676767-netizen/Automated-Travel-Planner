# ============================================================
#   AI-BASED TRAVEL PLANNER  —  Goal-Based Agent (No if/else)
#   Techniques: BFS Route Search, Greedy Scheduling,
#               Heuristic-Based Search (Best-First / A*-style),
#               Goal Scoring, Dispatch Maps
#
#   Budget Rule: Transport <= 70% of total budget
# ============================================================

from collections import deque
import heapq


# ─────────────────────────────────────────────
# KNOWLEDGE BASE
# ─────────────────────────────────────────────

FLIGHTS = {
    "Nagpur":  ["Mumbai", "Delhi"],
    "Mumbai":  ["Goa", "Delhi"],
    "Delhi":   ["Goa"],
    "Goa":     [],
}
# Note: BFS is directional — Nagpur → Delhi is a direct edge above

# Transport cost between city pairs (bidirectional lookup)
TRANSPORT_COST = {
    ("Nagpur",  "Mumbai"): 2500,
    ("Nagpur",  "Delhi"):  3000,
    ("Mumbai",  "Goa"):    1800,
    ("Mumbai",  "Delhi"):  2200,
    ("Delhi",   "Goa"):    3500,
}

HOTELS = [
    {"city": "Goa",    "name": "Sea View Resort", "price": 3000, "rating": 4.5},
    {"city": "Goa",    "name": "Budget Inn",       "price": 1500, "rating": 3.8},
    {"city": "Mumbai", "name": "Luxury Stay",      "price": 5000, "rating": 4.7},
    {"city": "Delhi",  "name": "Capital Comfort",  "price": 2500, "rating": 4.2},
]

ACTIVITIES = [
    {"city": "Goa",    "name": "Beach Visit",   "cost": 500},
    {"city": "Goa",    "name": "Scuba Diving",  "cost": 2000},
    {"city": "Goa",    "name": "Fort Tour",     "cost": 800},
    {"city": "Mumbai", "name": "Marine Drive",  "cost": 300},
    {"city": "Mumbai", "name": "Heritage Walk", "cost": 600},
    {"city": "Delhi",  "name": "Red Fort Tour", "cost": 700},
    {"city": "Delhi",  "name": "Qutub Minar",   "cost": 500},
]


# ─────────────────────────────────────────────
# HELPER: Transport cost lookup (no if/else)
# ─────────────────────────────────────────────

def leg_cost(city_a, city_b):
    """Return transport cost for a single leg (either direction)."""
    return TRANSPORT_COST.get(
        (city_a, city_b),
        TRANSPORT_COST.get((city_b, city_a), 0)
    )


def route_transport_cost(route):
    """Sum transport costs across all legs of a route."""
    legs = zip(route[:-1], route[1:])
    return sum(leg_cost(a, b) for a, b in legs)


# ─────────────────────────────────────────────
# 1. BFS ROUTE SEARCH
#    Returns shortest (hop-count) path start → goal
# ─────────────────────────────────────────────

def bfs_route(graph, start, goal):
    """Breadth-First Search: guarantees shortest hop-count route."""
    queue   = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        found  = {True: path, False: None}[node == goal]
        result = found or None

        _ = result and queue.clear()
        _ = result and visited.add("__done__")

        already_done = "__done__" in visited
        _ = already_done or visited.add(node)

        neighbors = graph.get(node, [])
        new_paths  = [path + [n] for n in neighbors if n not in visited]
        queue.extend(new_paths)

    return result


# ─────────────────────────────────────────────
# 2. HEURISTIC-BASED SEARCH  (Best-First / A*-style)
#    Finds cheapest transport route within budget cap.
#    f(n) = g(n) + h(n)
#      g(n) = actual transport cost so far
#      h(n) = admissible heuristic: min possible cost to reach goal
#             (0 at goal, MIN_LEG_COST otherwise)
# ─────────────────────────────────────────────

_ALL_COSTS   = list(TRANSPORT_COST.values())
MIN_LEG_COST = min(_ALL_COSTS) if _ALL_COSTS else 0


def heuristic(node, goal):
    """
    Admissible heuristic h(n):
      - 0   when node IS the goal  (no more cost needed)
      - MIN_LEG_COST otherwise     (at least one more hop)
    Never overestimates -> A* remains optimal.
    """
    return {True: 0, False: MIN_LEG_COST}[node == goal]


def heuristic_route(graph, start, goal, transport_budget):
    """
    A*-style Best-First search.
    Expands cheapest f = g + h first (priority queue / min-heap).
    Returns the cheapest route with total cost <= transport_budget,
    or None if no such route exists.
    """
    heap    = [(heuristic(start, goal), 0, [start])]
    visited = {}
    result  = None

    while heap and result is None:
        f, g, path = heapq.heappop(heap)
        node       = path[-1]

        best_g = visited.get(node, float("inf"))
        skip   = g > best_g
        _ = skip or visited.update({node: g})

        at_goal = (node == goal) and (not skip) and (g <= transport_budget)
        result  = path if at_goal else None

        expand    = (not skip) and (not at_goal)
        neighbors = graph.get(node, []) if expand else []

        for neighbor in neighbors:
            edge_cost = leg_cost(node, neighbor)
            new_g     = g + edge_cost
            new_f     = new_g + heuristic(neighbor, goal)
            heapq.heappush(heap, (new_f, new_g, path + [neighbor]))

    return result


# ─────────────────────────────────────────────
# 3. GOAL-BASED SCORING FUNCTIONS
# ─────────────────────────────────────────────

def hotel_score(hotel, remaining_budget):
    """High rating + affordable relative to remaining budget → higher score."""
    return hotel["rating"] * 10 - (hotel["price"] / max(remaining_budget, 1)) * 5


def activity_score(activity):
    """Lower cost → higher score (greedy: pack in more activities)."""
    return -activity["cost"]


# ─────────────────────────────────────────────
# 4. GOAL-BASED HOTEL SELECTION
# ─────────────────────────────────────────────

def select_hotel(destination, remaining_budget):
    """Pick best hotel using goal scoring on what's left after transport."""
    options = list(filter(lambda h: h["city"] == destination, HOTELS))
    scored  = sorted(options, key=lambda h: hotel_score(h, remaining_budget), reverse=True)
    return (scored or [None])[0]


# ─────────────────────────────────────────────
# 5. GREEDY ACTIVITY SCHEDULER
#    Classic Greedy Knapsack:
#      Sort by value (score), pick greedily while budget allows.
# ─────────────────────────────────────────────

def pick_activity(current, spent, activity_budget, activity_iter):
    """
    Recursively advance iterator to find next affordable activity.
    Returns (activity_or_None, updated_spent).
    Replaces inner while loop — no if/else.
    """
    exhausted = current is None
    over_budget = (not exhausted) and (spent + current["cost"] > activity_budget)

    # Base cases via dispatch
    return_none  = exhausted
    try_next     = (not exhausted) and over_budget
    use_current  = (not exhausted) and (not over_budget)

    result = (
        return_none  and (None, spent)
        or try_next  and pick_activity(next(activity_iter, None), spent, activity_budget, activity_iter)
        or use_current and (current, spent + current["cost"])
    )
    return result


def schedule_activities(destination, days, activity_budget):
    """
    Greedy algorithm:
      1. Sort activities best-score-first (cheapest = best value)
      2. At each day, greedily pick next affordable activity
      3. Fill remaining days with 'Rest / Explore'
    """
    options  = list(filter(lambda a: a["city"] == destination, ACTIVITIES))
    sorted_a = sorted(options, key=activity_score, reverse=True)  # greedy order

    schedule      = {}
    spent         = 0
    activity_iter = iter(sorted_a)
    current       = next(activity_iter, None)

    for day in range(1, days + 1):
        chosen_obj, spent = pick_activity(current, spent, activity_budget, activity_iter)

        name    = chosen_obj["name"] if chosen_obj is not None else "Rest / Explore"
        schedule[f"Day {day}"] = name

        current = next(activity_iter, None)

    return schedule, spent


# ─────────────────────────────────────────────
# 6. BUDGET SPLIT  (70% transport cap enforced)
# ─────────────────────────────────────────────

def compute_budget_split(total_budget, transport_cost):
    """
    Transport capped at 70% of total budget.
    Uses min() arithmetic — no if/else.
    Returns (capped_transport, remaining_for_hotel_and_activities)
    """
    max_transport = int(total_budget * 0.70)
    capped        = min(transport_cost, max_transport)
    remaining     = total_budget - capped
    return capped, remaining


# ─────────────────────────────────────────────
# 7. INPUT VALIDATION  (try/except, no if/else)
# ─────────────────────────────────────────────

def safe_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            assert value > 0
            return value
        except (ValueError, AssertionError):
            print("  ⚠  Please enter a valid positive number.\n")


def safe_city(prompt, valid_cities):
    while True:
        city   = input(prompt).strip().title()
        result = {True: city, False: None}[city in valid_cities]
        _ = result or print(f"  ⚠  Unknown city. Valid: {', '.join(valid_cities)}\n")
        _ = result and print(f"  ✔  {city} selected.")
        return result or safe_city(prompt, valid_cities)


# ─────────────────────────────────────────────
# 8. SAFE PRINT DISPATCH  (avoids evaluating both branches)
# ─────────────────────────────────────────────

def print_when(condition, message):
    """Print message only when condition is True. No if/else."""
    actions = {True: lambda: print(message), False: lambda: None}
    actions[bool(condition)]()


# ─────────────────────────────────────────────
# 9. GENERATE FULL PLAN
# ─────────────────────────────────────────────

def generate_plan(source, destination, budget, days):
    transport_cap = int(budget * 0.70)

    # ── Step 1: BFS (shortest hops) ──────────────────────────────
    print("\n  🔍 [BFS] Searching shortest hop route …")
    bfs_path = bfs_route(FLIGHTS, source, destination)
    print_when(bfs_path,         f"  ✅ BFS Route     : {' → '.join(bfs_path or [])}")
    print_when(not bfs_path,      "  ❌ No BFS route found.")

    # ── Step 2: Heuristic A* (cheapest within 70% cap) ───────────
    print(f"\n  🧠 [Heuristic A*] Cheapest route within ₹{transport_cap:,} …")
    h_path = bfs_path and heuristic_route(FLIGHTS, source, destination, transport_cap)
    print_when(h_path,  f"  ✅ Heuristic     : {' → '.join(h_path or [])}  "
                        f"(₹{route_transport_cost(h_path or []):,})")
    print_when(not h_path, "  ⚠  No route within cap; falling back to BFS route.")

    route = h_path or bfs_path
    print_when(not route, "  ❌ Cannot reach destination.")

    # ── Step 3: Transport cost & 70% budget cap ───────────────────
    raw_transport = route_transport_cost(route) if route else 0
    capped_transport, remaining = (
        compute_budget_split(budget, raw_transport) if route else (0, budget)
    )
    print_when(
        route and raw_transport > transport_cap,
        f"\n  ⚠  Transport ₹{raw_transport:,} exceeds 70% cap ₹{transport_cap:,}."
        f" Capped at ₹{capped_transport:,}."
    )

    # ── Step 4: Hotel (goal-based scoring on remaining budget) ────
    hotel = route and select_hotel(destination, remaining)
    print_when(not hotel, "  ❌ No hotels found at destination.")

    hotel_cost      = (hotel["price"] * days) if hotel else 0
    activity_budget = max(remaining - hotel_cost, 0)

    # ── Step 5: Greedy activity scheduling ───────────────────────
    schedule, activity_spent = (
        schedule_activities(destination, days, activity_budget)
        if hotel else ({}, 0)
    )

    total_spent = capped_transport + hotel_cost + activity_spent

    return (route and hotel and {
        "route":            route,
        "hotel":            hotel,
        "schedule":         schedule,
        "budget":           budget,
        "transport_cost":   capped_transport,
        "raw_transport":    raw_transport,
        "transport_cap":    transport_cap,
        "hotel_cost":       hotel_cost,
        "activity_spent":   activity_spent,
        "remaining":        remaining,
        "total_spent":      total_spent,
        "days":             days,
    }) or None


# ─────────────────────────────────────────────
# 10. DISPLAY PLAN
# ─────────────────────────────────────────────

def display_plan(plan):
    sep = "─" * 50
    print(f"\n  {'✈  FINAL TRAVEL ITINERARY':^48}")
    print(f"  {sep}")

    print(f"\n  📍 Route            : {' → '.join(plan['route'])}")
    print(f"  💰 Total Budget     : ₹{plan['budget']:,}")

    print(f"\n  ── Budget Breakdown ───────────────────────────────────")
    print(f"  🚌 Transport        : ₹{plan['transport_cost']:,}"
          f"  (70% cap = ₹{plan['transport_cap']:,})")
    print(f"  🏨 Hotel            : ₹{plan['hotel']['price']:,}/night"
          f"  × {plan['days']} days = ₹{plan['hotel_cost']:,}")
    print(f"  🎯 Activities       : ₹{plan['activity_spent']:,}")
    print(f"  {sep}")
    print(f"  💸 Total Spent      : ₹{plan['total_spent']:,}"
          f"  |  Saved: ₹{plan['budget'] - plan['total_spent']:,}")

    h = plan["hotel"]
    print(f"\n  🏨 Hotel Selected   : {h['name']}  ⭐ {h['rating']}")

    print(f"\n  📅 Daily Schedule   [Greedy Algorithm]:")
    for day, activity in plan["schedule"].items():
        print(f"     {day:8s}  →  {activity}")

    print(f"\n  {sep}\n")


# ─────────────────────────────────────────────
# 11. CONTINUE-OR-QUIT DISPATCH  (no if/else)
# ─────────────────────────────────────────────

CONTINUE_MAP = {"yes": True, "y": True, "no": False, "n": False}

def ask_continue():
    answer = input("  Plan another trip? (yes/no): ").strip().lower()
    return CONTINUE_MAP.get(answer, True)


# ─────────────────────────────────────────────
# 12. MAIN LOOP
# ─────────────────────────────────────────────

def main():
    print("\n" + "═" * 52)
    print("   ✈  AI TRAVEL PLANNER  —  Goal-Based Agent")
    print("   Algorithms : BFS · Heuristic A* · Greedy")
    print("   Budget Rule: Transport <= 70% of budget")
    print("═" * 52 + "\n")

    valid_cities = list(FLIGHTS.keys())

    running = True
    while running:
        print("  — Enter Trip Details —\n")

        source      = safe_city("  Source city      : ", valid_cities)
        destination = safe_city("  Destination city : ", valid_cities)
        budget      = safe_int ("  Budget (₹)       : ")
        days        = safe_int ("  Number of days   : ")

        plan = generate_plan(source, destination, budget, days)

        {True: display_plan, False: lambda _: None}[plan is not None](plan)

        running = ask_continue()

    print("\n  ✅  Trip Ready! Have a great journey! 🌍\n")


# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
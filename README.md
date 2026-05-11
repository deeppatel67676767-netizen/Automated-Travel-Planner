# ✈️ Automated Travel Planner

<p align="center">
  <b>
    A terminal-based intelligent travel planning system built using Classical AI algorithms —
    Breadth-First Search (BFS), A* Heuristic Search, and the Greedy Knapsack algorithm.
  </b>
</p>

<p align="center">
  The planner acts as a Goal-Based Agent that selects optimal routes, hotels, and daily activities
  within a given budget, while enforcing a 70% transport spending cap.
</p>

---

# 🎯 Objective

To design and implement a terminal-based AI Travel Planner that applies classical AI search and optimization algorithms — BFS, A* Heuristic Search, and Greedy Knapsack — to automate route discovery, hotel selection, and activity scheduling, while intelligently managing a user-defined budget with a 70% transport spending constraint.

---

# 📌 Overview

This project demonstrates how Classical AI techniques can be applied to a real-world decision-making problem — travel planning.

Rather than relying on hard-coded rules or brute-force enumeration, the system uses three distinct AI/search strategies to make intelligent decisions at each stage of planning:

<br>

| Stage | AI Technique |
|---|---|
| Find available route | Breadth-First Search (BFS) |
| Find cheapest route within budget | A* Heuristic Search |
| Select best hotel | Goal-Based Scoring Function |
| Schedule daily activities | Greedy Knapsack Algorithm |

<br>

The planner is entirely terminal-based, requires no external libraries or API keys, and runs on plain Python 3.

---

# 🚀 Features

✅ BFS route discovery — finds the shortest (fewest hops) path between cities  
✅ A* heuristic search — finds the cheapest route within the 70% transport budget cap  
✅ Goal-based hotel selection — ranks hotels by a weighted score of rating vs. cost  
✅ Greedy activity scheduling — maximises activities per day within the remaining budget  
✅ 70% transport cap — enforces that transport costs never exceed 70% of total budget  
✅ Automatic budget breakdown — shows transport, hotel, activity, and savings clearly  
✅ Multi-trip support — plan multiple trips in a single session  
✅ Input validation — handles invalid cities and non-numeric inputs gracefully  

---

# 🧠 AI Algorithms Used

---

# 1️⃣ Breadth-First Search (BFS)

### Purpose
Find the shortest path (fewest stops) between source and destination cities.

### Explanation
BFS explores the flight graph level by level using a queue (FIFO). It is guaranteed to find the path with the minimum number of hops, since it exhausts all paths of length `k` before exploring paths of length `k+1`.

---

# 2️⃣ A* Heuristic Search

### Purpose
Find the cheapest route that stays within the 70% transport budget cap.

---

# 3️⃣ Greedy Knapsack (Activity Scheduling)

### Purpose
Assign the best possible activities to each day without exceeding the activity budget.

### Explanation
At each day slot, the algorithm picks the next activity that fits within the remaining activity budget. If none fits, it assigns `"Rest / Explore"`.

This is the classic Greedy Fractional Knapsack approach applied to time slots.

### Why Greedy Works Here
Activities are independent (no dependencies), and the problem asks for maximum coverage within a fixed budget — the greedy choice property holds.

---

# 4️⃣ Goal-Based Scoring (Hotel Selection)

### Purpose
Select the best hotel by scoring each option against a dual goal — high rating and affordable price relative to remaining budget.

### Formula Used

```python
hotel_score = (rating × 10) − (price / remaining_budget × 5)
```

### Explanation
This formula rewards hotels that are highly rated and penalises those that consume a large fraction of the remaining budget. The hotel with the highest score is selected.

---

# 🔄 How It Works — Step by Step

```text
User Input
  └── source, destination, budget, days
        │
        ▼
Step 1: BFS
  └── Find shortest hop-count route (Nagpur → Mumbai → Goa)
        │
        ▼
Step 2: A* Heuristic Search
  └── Find cheapest route within 70% budget cap
  └── Falls back to BFS route if no cheaper route exists
        │
        ▼
Step 3: Budget Split (70% rule)
  └── capped_transport = min(actual_cost, budget × 0.70)
  └── remaining        = budget − capped_transport
        │
        ▼
Step 4: Hotel Selection (Goal-Based Scoring)
  └── Score each hotel at destination
  └── Select highest scorer
  └── hotel_cost = price × days
        │
        ▼
Step 5: Activity Scheduling (Greedy Knapsack)
  └── activity_budget = remaining − hotel_cost
  └── Sort by score (cheapest first)
  └── Greedily assign one activity per day
  └── Fill overflow days with "Rest / Explore"
        │
        ▼
Display Final Itinerary
  └── Route, budget breakdown, hotel, daily schedule
```

---

# 💻 Sample Output

```text
════════════════════════════════════════════════════
   ✈  AI TRAVEL PLANNER  —  Goal-Based Agent
   Algorithms : BFS · Heuristic A* · Greedy
   Budget Rule: Transport <= 70% of budget
════════════════════════════════════════════════════

  — Enter Trip Details —

  Source city      :   ✔  Nagpur selected.
  Destination city :   ✔  Goa selected.
  Budget (₹)       : 15000
  Number of days   : 3

  🔍 [BFS] Searching shortest hop route …
  ✅ BFS Route     : Nagpur → Mumbai → Goa

  🧠 [Heuristic A*] Cheapest route within ₹10,500 …
  ✅ Heuristic     : Nagpur → Mumbai → Goa  (₹4,300)

             ✈  FINAL TRAVEL ITINERARY
  ──────────────────────────────────────────────────

  📍 Route            : Nagpur → Mumbai → Goa
  💰 Total Budget     : ₹15,000

  ── Budget Breakdown ─────────────────────────────
  🚌 Transport        : ₹4,300  (70% cap = ₹10,500)
  🏨 Hotel            : ₹3,000/night  × 3 days = ₹9,000
  🎯 Activities       : ₹1,300
  ──────────────────────────────────────────────────
  💸 Total Spent      : ₹14,600  |  Saved: ₹400

  🏨 Hotel Selected   : Sea View Resort  ⭐ 4.5

  📅 Daily Schedule   [Greedy Algorithm]:
     Day 1     →  Beach Visit
     Day 2     →  Fort Tour
     Day 3     →  Rest / Explore

  ──────────────────────────────────────────────────
```

---

# ⚙️ Getting Started

## 📋 Prerequisites

- Python 3.7 or higher
- No external packages required — uses only Python standard library (`collections`, `heapq`)

---

# 📥 Installation

```bash
# Clone the repository
git clone https://github.com/aryanpol73/Automated-Travel-Planner.git

# Navigate to the project directory
cd Automated-Travel-Planner
```

---

# ▶️ RUN

```bash
python main.py
```

---

# 🌍 VALID SOURCE CITIES

```text
Nagpur | Mumbai | Delhi | Goa
```

---

# 📚 Concepts Reference

| Term | Definition |
|---|---|
| BFS | Breadth-First Search — graph traversal using a queue; finds shortest hop-count path |
| A* Search | Informed search using f(n) = g(n) + h(n); finds optimal-cost path |
| Admissible Heuristic | A heuristic that never overestimates the true remaining cost; required for A* optimality |
| Greedy Algorithm | Makes the locally optimal choice at each step; used here for activity scheduling |
| Greedy Knapsack | Fractional knapsack variant — sort by value, pick while capacity allows |
| Goal-Based Agent | AI agent that selects actions to maximise a defined goal/score function |
| Min-Heap | Priority queue where the smallest element is always popped first; used in A* |
| Knowledge Base | Static structured data (flights, hotels, activities) the agent reasons over |

---

# 🔮 Future Improvements

- Add more cities and real flight data loaded from a JSON/CSV file
- Support multi-destination trip planning
- Add preference filters (e.g., beach only, vegetarian food)
- Implement Dijkstra's algorithm as an alternative to A* for comparison
- Build a web interface using Flask or FastAPI
- Add date-based availability for hotels and activities
- Export itinerary to PDF


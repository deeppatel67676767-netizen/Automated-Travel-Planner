Automated Travel Planner (Goal-Based AI)

A modular Python CLI application that generates a travel plan from a destination, total budget, and trip duration.

The planner behaves like a simple goal-based AI agent. Its goal is to create a complete travel plan containing transport, hotel, and day-wise activities while respecting the user's budget. It uses a JSON knowledge base, filters options through budget constraints, selects strong options by rating and price, and greedily assigns top-rated activities across the trip days.

Project Structure

main.py - CLI interface and formatted output
planner.py - goal-based travel agent and planning flow
knowledge_base.py - JSON dataset loader
constraints.py - budget filtering and best-option selection
itinerary.py - greedy day-wise activity assignment
travel_data.json - sample dataset with transport, hotels, and activities

How to Run
Make sure Python 3.10 or newer is installed.
python main.py

Then enter:

destination, such as Goa, Paris, or Tokyo
total budget
number of travel days

EXAMPLE:
Automated Travel Planner (Goal-Based AI)
Available destinations: Goa, Paris, Tokyo
Enter destination: Goa
Enter total budget: 500
Enter number of days: 3

The app displays:

selected transport
selected hotel
day-wise itinerary
estimated total cost and remaining budget
=======
Automated Travel Planner (Goal-Based AI)
A modular Python CLI application that generates a travel plan from a destination, total budget, and trip duration.

The planner behaves like a simple goal-based AI agent. Its goal is to create a complete travel plan containing transport, hotel, and day-wise activities while respecting the user's budget. It uses a JSON knowledge base, filters options through budget constraints, selects strong options by rating and price, and greedily assigns top-rated activities across the trip days.

Project Structure

main.py - CLI interface and formatted output
planner.py - goal-based travel agent and planning flow
knowledge_base.py - JSON dataset loader
constraints.py - budget filtering and best-option selection
itinerary.py - greedy day-wise activity assignment
travel_data.json - sample dataset with transport, hotels, and activities

How to Run
Make sure Python 3.10 or newer is installed.
python main.py

Then enter:

destination, such as Goa, Paris, or Tokyo
total budget
number of travel days

EXAMPLE:
Automated Travel Planner (Goal-Based AI)
Available destinations: Goa, Paris, Tokyo
Enter destination: Goa
Enter total budget: 500
Enter number of days: 3

The app displays:

selected transport
selected hotel
day-wise itinerary
estimated total cost and remaining budget
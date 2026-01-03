# Cheapest Flights Within K Stops - Solution

## Problem Description
This solution addresses the LeetCode problem "Cheapest Flights Within K Stops". Given a list of flights with prices and a maximum number of stops, find the cheapest price to travel from a source city to a destination city.

## Algorithm Explanation
The solution uses a modified Dijkstra's algorithm with the following key features:

1. **State Representation**: Each state in the priority queue contains (cost, city, stops_used)
2. **Stop Constraint**: The algorithm respects the maximum number of stops allowed
3. **Optimal Substructure**: Uses dynamic programming principles to avoid revisiting expensive paths
4. **Priority Queue**: Ensures we always explore the cheapest path first

### Time Complexity: O(E + V * K * log(V * K))
- E: Number of flights (edges)
- V: Number of cities (vertices)  
- K: Maximum stops allowed

### Space Complexity: O(V * K)
- For storing visited states and the priority queue

## Project Structure
```
CheapestFlights/
├── CheapestFlights.sln              # Visual Studio Solution file
├── CheapestFlights/
│   ├── CheapestFlights.pyproj       # Main project file
│   ├── main.py                      # Console application entry point
│   ├── flight_solver.py             # Core algorithm implementation
│   ├── input.json                   # Default input file
│   ├── test_input_1.json           # Additional test case 1
│   └── test_input_2.json           # Additional test case 2
├── CheapestFlights.Tests/
│   ├── CheapestFlights.Tests.pyproj # Test project file
│   └── test_flight_solver.py        # Comprehensive unit tests
└── README.md                        # This documentation
```

## How to Run

### Running the Main Application
```bash
cd CheapestFlights
python main.py                    # Uses default input.json
python main.py test_input_1.json  # Uses custom input file
```

### Running Unit Tests
```bash
cd CheapestFlights.Tests
python test_flight_solver.py
```

## Input Format
The application expects a JSON file with the following structure:
```json
{
    "n": 4,                    // Number of cities
    "flights": [               // List of flights [from, to, price]
        [0, 1, 100],
        [1, 2, 100],
        [2, 0, 100],
        [1, 3, 600],
        [2, 3, 200]
    ],
    "src": 0,                  // Source city
    "dst": 3,                  // Destination city
    "k": 1                     // Maximum stops allowed
}
```

## Output Format
The application displays:
1. Problem information (cities, flights, constraints)
2. Flight connections with prices
3. Final result (cheapest price or "No path found")

## Test Cases Covered
The unit tests include:
- Basic functionality with known solutions
- Edge cases (no solution, direct flights, circular paths)
- Boundary conditions (k=0, empty flights, same src/dst)
- Multiple path scenarios (choosing optimal route)
- Input validation and error handling

## Key Features
- **Robust Input Validation**: Checks for required fields and data types
- **Error Handling**: Graceful handling of file not found and invalid JSON
- **Comprehensive Testing**: 15+ test cases covering all scenarios
- **Clear Output**: Formatted display of problem and solution
- **Flexible Input**: Supports custom input files via command line

## Interview Preparation Notes
- The algorithm handles the constraint of maximum stops efficiently
- Time complexity is optimal for this type of graph problem
- The solution is extensible for additional requirements
- Code is well-documented and follows Python best practices
- Unit tests demonstrate thorough understanding of edge cases
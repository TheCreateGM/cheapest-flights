"""
Main console application for Cheapest Flights Within K Stops problem.
Reads input from JSON file and displays the result.
"""
import json
import sys
import os
from flight_solver import FlightSolver


def load_input_data(filename: str) -> dict:
    """
    Load input data from JSON file.
    
    Args:
        filename: Path to the JSON input file
        
    Returns:
        Dictionary containing the input data
        
    Raises:
        FileNotFoundError: If the input file doesn't exist
        json.JSONDecodeError: If the JSON is invalid
    """
    try:
        with open(filename, 'r') as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        print(f"Error: Input file '{filename}' not found.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in file '{filename}': {e}")
        sys.exit(1)


def validate_input_data(data: dict) -> bool:
    """
    Validate that the input data contains all required fields.
    
    Args:
        data: Input data dictionary
        
    Returns:
        True if valid, False otherwise
    """
    required_fields = ['n', 'flights', 'src', 'dst', 'k']
    
    for field in required_fields:
        if field not in data:
            print(f"Error: Missing required field '{field}' in input data.")
            return False
    
    # Validate data types and ranges
    if not isinstance(data['n'], int) or data['n'] <= 0:
        print("Error: 'n' must be a positive integer.")
        return False
        
    if not isinstance(data['flights'], list):
        print("Error: 'flights' must be a list.")
        return False
        
    for i, flight in enumerate(data['flights']):
        if not isinstance(flight, list) or len(flight) != 3:
            print(f"Error: Flight {i} must be a list of 3 integers [from, to, price].")
            return False
            
    if not isinstance(data['src'], int) or data['src'] < 0:
        print("Error: 'src' must be a non-negative integer.")
        return False
        
    if not isinstance(data['dst'], int) or data['dst'] < 0:
        print("Error: 'dst' must be a non-negative integer.")
        return False
        
    if not isinstance(data['k'], int) or data['k'] < 0:
        print("Error: 'k' must be a non-negative integer.")
        return False
    
    return True


def display_problem_info(data: dict) -> None:
    """
    Display the problem information in a formatted way.
    
    Args:
        data: Input data dictionary
    """
    print("=" * 60)
    print("CHEAPEST FLIGHTS WITHIN K STOPS")
    print("=" * 60)
    print(f"Number of cities: {data['n']}")
    print(f"Source city: {data['src']}")
    print(f"Destination city: {data['dst']}")
    print(f"Maximum stops allowed: {data['k']}")
    print(f"Number of flights: {len(data['flights'])}")
    print("\nFlight connections:")
    for i, (from_city, to_city, price) in enumerate(data['flights']):
        print(f"  {i+1}. City {from_city} -> City {to_city} (Price: ${price})")
    print("-" * 60)


def main():
    """
    Main function to run the console application.
    """
    print("Cheapest Flights Within K Stops - Console Application")
    print("=" * 55)
    
    # Default input file name
    input_filename = "input.json"
    
    # Check if custom input file is provided as command line argument
    if len(sys.argv) > 1:
        input_filename = sys.argv[1]
    
    print(f"Loading input from: {input_filename}")
    
    # Load and validate input data
    input_data = load_input_data(input_filename)
    
    if not validate_input_data(input_data):
        sys.exit(1)
    
    # Display problem information
    display_problem_info(input_data)
    
    # Solve the problem
    solver = FlightSolver()
    
    print("Calculating cheapest flight path...")
    result = solver.solve_from_input(input_data)
    
    # Display results
    print("\nRESULT:")
    if result == -1:
        print(f"No flight path found from city {input_data['src']} to city {input_data['dst']} "
              f"with at most {input_data['k']} stops.")
    else:
        print(f"Cheapest price from city {input_data['src']} to city {input_data['dst']} "
              f"with at most {input_data['k']} stops: ${result}")
    
    print("=" * 60)
    print("Application completed successfully.")


if __name__ == "__main__":
    main()
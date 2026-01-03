#!/bin/bash
echo "Cheapest Flights Within K Stops - Application Runner"
echo "====================================================="
echo

echo "Running main application with default input..."
cd CheapestFlights
python main.py
echo

echo "Running with test input 1..."
python main.py test_input_1.json
echo

echo "Running with test input 2..."
python main.py test_input_2.json
echo

echo "Running unit tests..."
cd ../CheapestFlights.Tests
python test_flight_solver.py
echo

echo "All tests completed!"
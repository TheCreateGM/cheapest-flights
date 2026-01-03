"""
Unit tests for the Cheapest Flights Within K Stops solution.
Tests all possible scenarios and edge cases.
"""
import unittest
import sys
import os

# Add the parent directory to the path to import the flight_solver module
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'CheapestFlights'))

from flight_solver import FlightSolver


class TestFlightSolver(unittest.TestCase):
    """Test cases for FlightSolver class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.solver = FlightSolver()
    
    def test_basic_case_with_solution(self):
        """Test basic case from LeetCode example 1."""
        n = 4
        flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
        src = 0
        dst = 3
        k = 1
        expected = 700  # 0->1->3 = 100+600 = 700
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_no_solution_within_k_stops(self):
        """Test case where no solution exists within k stops."""
        n = 3
        flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
        src = 0
        dst = 2
        k = 0  # Direct flight only
        expected = 500  # Direct flight 0->2
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_no_path_exists(self):
        """Test case where no path exists at all."""
        n = 3
        flights = [[0, 1, 100]]
        src = 0
        dst = 2
        k = 5
        expected = -1  # No path from 0 to 2
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_direct_flight_available(self):
        """Test case with direct flight available."""
        n = 3
        flights = [[0, 1, 100], [1, 2, 100], [0, 2, 150]]
        src = 0
        dst = 2
        k = 0
        expected = 150  # Direct flight 0->2
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_multiple_paths_choose_cheapest(self):
        """Test case with multiple paths, should choose cheapest."""
        n = 4
        flights = [
            [0, 1, 100], [1, 3, 200],  # Path 1: 0->1->3 = 300
            [0, 2, 150], [2, 3, 100],  # Path 2: 0->2->3 = 250 (cheaper)
            [0, 3, 400]                # Direct: 0->3 = 400
        ]
        src = 0
        dst = 3
        k = 1
        expected = 250  # Cheapest path with 1 stop: 0->2->3
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_same_source_and_destination(self):
        """Test case where source equals destination."""
        n = 3
        flights = [[0, 1, 100], [1, 2, 100]]
        src = 0
        dst = 0
        k = 0
        expected = 0  # Already at destination
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_large_k_value(self):
        """Test case with large k value (more stops than needed)."""
        n = 4
        flights = [[0, 1, 100], [1, 2, 100], [2, 3, 100]]
        src = 0
        dst = 3
        k = 10  # Much larger than needed
        expected = 300  # 0->1->2->3
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_circular_flights(self):
        """Test case with circular flight paths."""
        n = 3
        flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100]]
        src = 0
        dst = 2
        k = 1
        expected = 200  # 0->1->2
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_expensive_direct_vs_cheap_indirect(self):
        """Test choosing indirect cheap path over expensive direct path."""
        n = 3
        flights = [[0, 2, 1000], [0, 1, 50], [1, 2, 50]]
        src = 0
        dst = 2
        k = 1
        expected = 100  # 0->1->2 = 100 (cheaper than direct 1000)
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_single_city(self):
        """Test edge case with single city."""
        n = 1
        flights = []
        src = 0
        dst = 0
        k = 0
        expected = 0  # Already at destination
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_solve_from_input_method(self):
        """Test the solve_from_input method with JSON-like input."""
        input_data = {
            "n": 4,
            "flights": [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]],
            "src": 0,
            "dst": 3,
            "k": 1
        }
        expected = 700
        
        result = self.solver.solve_from_input(input_data)
        self.assertEqual(result, expected)
    
    def test_build_graph_method(self):
        """Test the build_graph method creates correct adjacency list."""
        flights = [[0, 1, 100], [1, 2, 200], [0, 2, 300]]
        self.solver.build_graph(flights)
        
        # Check if graph is built correctly
        self.assertIn(0, self.solver.graph)
        self.assertIn(1, self.solver.graph)
        self.assertEqual(len(self.solver.graph[0]), 2)  # 0 has 2 outgoing flights
        self.assertEqual(len(self.solver.graph[1]), 1)  # 1 has 1 outgoing flight
        
        # Check specific connections
        self.assertIn((1, 100), self.solver.graph[0])
        self.assertIn((2, 300), self.solver.graph[0])
        self.assertIn((2, 200), self.solver.graph[1])


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.solver = FlightSolver()
    
    def test_zero_stops_allowed(self):
        """Test with k=0 (only direct flights allowed)."""
        n = 3
        flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
        src = 0
        dst = 2
        k = 0
        expected = 500  # Only direct flight allowed
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_no_flights_available(self):
        """Test with empty flights list."""
        n = 3
        flights = []
        src = 0
        dst = 2
        k = 5
        expected = -1  # No flights available
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)
    
    def test_high_price_flights(self):
        """Test with very high price flights."""
        n = 3
        flights = [[0, 1, 10000], [1, 2, 10000]]
        src = 0
        dst = 2
        k = 1
        expected = 20000  # Sum of high prices
        
        result = self.solver.find_cheapest_price(n, flights, src, dst, k)
        self.assertEqual(result, expected)


def run_all_tests():
    """Run all test cases and display results."""
    print("Running Cheapest Flights Unit Tests")
    print("=" * 50)
    
    # Create test suite
    loader = unittest.TestLoader()
    test_suite = unittest.TestSuite()
    
    # Add all test cases
    test_suite.addTests(loader.loadTestsFromTestCase(TestFlightSolver))
    test_suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Display summary
    print("\n" + "=" * 50)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.failures:
        print("\nFailures:")
        for test, traceback in result.failures:
            print(f"- {test}: {traceback}")
    
    if result.errors:
        print("\nErrors:")
        for test, traceback in result.errors:
            print(f"- {test}: {traceback}")
    
    success = len(result.failures) == 0 and len(result.errors) == 0
    print(f"\nOverall result: {'PASSED' if success else 'FAILED'}")
    
    return success


if __name__ == "__main__":
    run_all_tests()
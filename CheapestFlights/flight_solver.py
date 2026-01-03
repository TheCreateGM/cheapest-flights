"""
Cheapest Flights Within K Stops Solution
Uses modified Dijkstra's algorithm to find the cheapest flight path with at most K stops.
"""
import heapq
from typing import List, Tuple, Dict
from collections import defaultdict


class FlightSolver:
    """
    Solves the cheapest flights problem using Dijkstra's algorithm with stop constraints.
    """
    
    def __init__(self):
        self.graph = defaultdict(list)
    
    def build_graph(self, flights: List[List[int]]) -> None:
        """
        Build adjacency list representation of the flight network.
        
        Args:
            flights: List of [from, to, price] flight information
        """
        self.graph.clear()
        for from_city, to_city, price in flights:
            self.graph[from_city].append((to_city, price))
    
    def find_cheapest_price(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        """
        Find the cheapest price from src to dst with at most k stops.
        
        Args:
            n: Number of cities
            flights: List of flights [from, to, price]
            src: Source city
            dst: Destination city
            k: Maximum number of stops allowed
            
        Returns:
            Cheapest price, or -1 if no path exists within k stops
        """
        self.build_graph(flights)
        
        # Priority queue: (cost, current_city, stops_used)
        pq = [(0, src, 0)]
        
        # Track minimum cost to reach each city with specific number of stops
        # visited[city][stops] = minimum_cost
        visited = {}
        
        while pq:
            cost, city, stops = heapq.heappop(pq)
            
            # If we reached destination, return the cost
            if city == dst:
                return cost
            
            # Skip if we've used too many stops
            if stops > k:
                continue
                
            # Skip if we've already found a cheaper path to this city with same or fewer stops
            if (city, stops) in visited and visited[(city, stops)] <= cost:
                continue
                
            visited[(city, stops)] = cost
            
            # Explore neighboring cities
            for next_city, price in self.graph[city]:
                new_cost = cost + price
                new_stops = stops + 1
                
                # Only add to queue if we haven't exceeded stop limit
                if new_stops <= k + 1:  # +1 because stops count intermediate cities
                    heapq.heappush(pq, (new_cost, next_city, new_stops))
        
        return -1  # No path found within k stops
    
    def solve_from_input(self, input_data: Dict) -> int:
        """
        Solve the problem using input data from JSON.
        
        Args:
            input_data: Dictionary containing n, flights, src, dst, k
            
        Returns:
            Cheapest price or -1 if no solution
        """
        n = input_data['n']
        flights = input_data['flights']
        src = input_data['src']
        dst = input_data['dst']
        k = input_data['k']
        
        return self.find_cheapest_price(n, flights, src, dst, k)
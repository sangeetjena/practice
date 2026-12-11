"""
https://leetcode.com/problems/bus-routes/description/


You are given an array routes representing bus routes where routes[i] is a bus route that the ith bus repeats forever.

For example, if routes[0] = [1, 5, 7], this means that the 0th bus travels in the sequence 1 -> 5 -> 7 -> 1 -> 5 -> 7 -> 1 -> ... forever.
You will start at the bus stop source (You are not on any bus initially), and you want to go to the bus stop target. You can travel between bus stops by buses only.

Return the least number of buses you must take to travel from source to target. Return -1 if it is not possible.

 

Example 1:

Input: routes = [[1,2,7],[3,6,7]], source = 1, target = 6
Output: 2
Explanation: The best strategy is take the first bus to the bus stop 7, then take the second bus to the bus stop 6.
Example 2:

Input: routes = [[7,12],[4,5,15],[6],[15,19],[9,12,13]], source = 15, target = 12
Output: -1

"""


import heapq
from collections import defaultdict


class Solution:
    def numBusesToDestination(
        self,
        routes: list[list[int]],
        source: int,
        target: int
    ) -> int:
        if source == target:
            return 0

        graph = defaultdict(list)
        heap = []
        distance = {}

        for bus_id, stops in enumerate(routes):
            if source in stops:
                distance[(source, bus_id)] = 1
                heapq.heappush(heap, (1, source, bus_id))

            for i, stop in enumerate(stops):
                next_stop = stops[(i + 1) % len(stops)]
                graph[stop].append((next_stop, bus_id))

        while heap:
            bus_count, stop, bus_id = heapq.heappop(heap)
            state = (stop, bus_id)

            # Ignore an older, more expensive heap entry.
            if bus_count > distance[state]:
                continue

            if stop == target:
                return bus_count

            for next_stop, next_bus in graph[stop]:
                next_count = bus_count + (next_bus != bus_id)
                next_state = (next_stop, next_bus)

                if next_count < distance.get(next_state, float("inf")):
                    # Record BEFORE pushing to prevent equal-cost duplicates.
                    distance[next_state] = next_count

                    heapq.heappush(
                        heap,
                        (next_count, next_stop, next_bus)
                    )

        return -1

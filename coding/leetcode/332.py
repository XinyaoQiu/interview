from typing import *


class Solution:
    # Idea: tickets are directed edges; find a path from "JFK" that uses every
    # edge exactly once, choosing the lexically smallest one.
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = {}
        # Reverse order so that pop() returns the smallest destination.
        for src, dst in sorted(tickets, reverse=True):
            graph.setdefault(src, []).append(dst)

        route = []

        def visit(airport: str) -> None:
            while graph.get(airport):
                visit(graph[airport].pop())
            route.append(airport)

        visit("JFK")
        return route[::-1]

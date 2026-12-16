from typing import *


class Solution:
    # Idea: tickets are directed edges; find a path from "JFK" that uses every
    # edge exactly once, choosing the lexically smallest one.
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = {}
        for src, dst in sorted(tickets):
            graph.setdefault(src, []).append(dst)

        route = ["JFK"]

        def backtrack() -> bool:
            if len(route) == len(tickets) + 1:
                return True
            options = graph.get(route[-1], [])
            for i in range(len(options)):
                # Take the ticket, and put it back if it leads to a dead end.
                dst = options.pop(i)
                route.append(dst)
                if backtrack():
                    return True
                route.pop()
                options.insert(i, dst)
            return False

        backtrack()
        return route

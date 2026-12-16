from typing import *


class Solution:
    # Idea: tickets are directed edges; find a path from "JFK" that uses every
    # edge exactly once, choosing the lexically smallest one.
    # Such an Eulerian path is guaranteed to exist, so a post-order DFS works:
    # an airport is recorded only after all of its outgoing tickets are used.
    # A dead end is therefore recorded first and lands at the end of the route.
    # Time: O(E log E) for sorting the tickets. Space: O(E).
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


if __name__ == "__main__":
    s = Solution()
    cases = [
        (
            [["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]],
            ["JFK", "MUC", "LHR", "SFO", "SJC"],
        ),
        (
            [["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]],
            ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"],
        ),
        # The smallest first choice is a dead end and must be flown last.
        ([["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]], ["JFK", "NRT", "JFK", "KUL"]),
        # Duplicate tickets must each be used.
        (
            [["JFK", "ATL"], ["ATL", "JFK"], ["JFK", "ATL"]],
            ["JFK", "ATL", "JFK", "ATL"],
        ),
        ([["JFK", "AAA"]], ["JFK", "AAA"]),
    ]
    for tickets, want in cases:
        got = s.findItinerary(tickets)
        assert got == want, (tickets, got, want)
    print("all tests passed")

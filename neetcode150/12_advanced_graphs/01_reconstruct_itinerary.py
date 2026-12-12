"""
Reconstruct Itinerary  [Hard]  LeetCode #332
https://leetcode.com/problems/reconstruct-itinerary/
Pattern: Eulerian path (Hierholzer's algorithm)

Prompt:
    tickets is a list of flights [from, to]. One person used ALL of the tickets,
    each exactly once, starting from "JFK". Rebuild their trip as a list of
    airports. If several complete itineraries are possible, return the one that
    is smallest in lexical order when compared airport by airport.
    At least one valid itinerary is guaranteed.

Examples:
    find_itinerary([["MUC","LHR"], ["JFK","MUC"], ["SFO","SJC"], ["LHR","SFO"]])
        -> ["JFK", "MUC", "LHR", "SFO", "SJC"]
    find_itinerary([["JFK","SFO"], ["JFK","ATL"], ["SFO","ATL"], ["ATL","JFK"], ["ATL","SFO"]])
        -> ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"]

Constraints:
    - 1 <= len(tickets) <= 300
    - Airport codes are 3 uppercase letters
    - Tickets may repeat; all of them must be used

Target complexity: O(E log E) time, O(E) space
Hint: Greedy smallest-first DFS can dead-end; append airports in post-order and reverse at the end.
"""

import copy


def find_itinerary(tickets: list[list[str]]) -> list[str]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]],), ["JFK", "MUC", "LHR", "SFO", "SJC"]),
        (([["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]],), ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"]),
        (([["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]],), ["JFK", "NRT", "JFK", "KUL"]),
        (([["JFK", "AAA"]],), ["JFK", "AAA"]),
        (([["JFK", "AAA"], ["AAA", "JFK"], ["JFK", "AAA"]],), ["JFK", "AAA", "JFK", "AAA"]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = find_itinerary(*copy.deepcopy(args))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  find_itinerary{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

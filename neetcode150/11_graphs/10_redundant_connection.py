"""
Redundant Connection  [Medium]  LeetCode #684
https://leetcode.com/problems/redundant-connection/
Pattern: Union-Find

Prompt:
    A tree with n nodes (labeled 1..n) had ONE extra edge added, so the graph now
    has exactly one cycle. edges lists the n undirected edges [a, b].
    Return an edge you can remove so that the result is a tree again. If more
    than one edge would work, return the one that appears LAST in edges.

Examples:
    find_redundant_connection([[1, 2], [1, 3], [2, 3]]) -> [2, 3]
    find_redundant_connection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]) -> [1, 4]

Constraints:
    - 3 <= n == len(edges) <= 1000
    - 1 <= a < b <= n in the original problem; no repeated edges
    - The graph is connected

Target complexity: O(n * alpha(n)) time, O(n) space
Hint: Process edges in order with union-find; the first edge whose endpoints are already connected is the answer.
"""


def find_redundant_connection(edges: list[list[int]]) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[1, 2], [1, 3], [2, 3]],), [2, 3]),
        (([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]],), [1, 4]),
        (([[1, 4], [3, 4], [1, 3], [1, 2], [4, 5]],), [1, 3]),
        (([[1, 2], [2, 3], [1, 3]],), [1, 3]),
        (([[3, 4], [1, 2], [2, 4], [3, 5], [2, 5]],), [2, 5]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = find_redundant_connection(*args)
            ok = list(got) == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  find_redundant_connection{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

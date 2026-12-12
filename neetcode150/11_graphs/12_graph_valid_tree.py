"""
Graph Valid Tree  [Medium]  LeetCode #261
https://leetcode.com/problems/graph-valid-tree/
Pattern: Union-Find / DFS (connected + no cycle)

Prompt:
    Given n nodes labeled 0..n-1 and a list of undirected edges, return True if
    these edges form a valid tree: all nodes connected and no cycles.

Examples:
    valid_tree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) -> True
    valid_tree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) -> False

Constraints:
    - 1 <= n <= 2000
    - 0 <= len(edges) <= 5000
    - No repeated edges or self-loops

Target complexity: O(V + E) time, O(V + E) space
Hint: A tree has exactly n - 1 edges; check that, then check everything is connected.
"""


def valid_tree(n: int, edges: list[list[int]]) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((5, [[0, 1], [0, 2], [0, 3], [1, 4]]), True),
        ((5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]), False),
        ((1, []), True),
        ((4, [[0, 1], [2, 3]]), False),
        ((2, []), False),
        ((3, [[0, 1], [1, 2]]), True),
        ((4, [[0, 1], [1, 2], [2, 0]]), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = valid_tree(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  valid_tree{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

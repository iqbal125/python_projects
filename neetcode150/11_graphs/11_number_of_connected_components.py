"""
Number of Connected Components in an Undirected Graph  [Medium]  LeetCode #323
https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/
Pattern: Union-Find (or DFS)

Prompt:
    You have n nodes labeled 0..n-1 and a list of undirected edges [a, b].
    Return how many connected components the graph has (an isolated node is
    its own component).

Examples:
    count_components(5, [[0, 1], [1, 2], [3, 4]]) -> 2
    count_components(5, [[0, 1], [1, 2], [2, 3], [3, 4]]) -> 1

Constraints:
    - 1 <= n <= 2000
    - 0 <= len(edges) <= 5000
    - No repeated edges or self-loops

Target complexity: O(V + E) time, O(V) space
Hint: Start with n components; every union that merges two different sets reduces the count by one.
"""


def count_components(n: int, edges: list[list[int]]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((5, [[0, 1], [1, 2], [3, 4]]), 2),
        ((5, [[0, 1], [1, 2], [2, 3], [3, 4]]), 1),
        ((1, []), 1),
        ((4, []), 4),
        ((6, [[0, 1], [2, 3], [4, 5], [1, 2]]), 2),
        ((4, [[0, 1], [1, 2], [2, 0]]), 2),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = count_components(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  count_components{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

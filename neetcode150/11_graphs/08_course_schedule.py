"""
Course Schedule  [Medium]  LeetCode #207
https://leetcode.com/problems/course-schedule/
Pattern: Cycle detection (DFS colors or Kahn's topological sort)

Prompt:
    There are num_courses courses labeled 0..num_courses-1. Each pair [a, b] in
    prerequisites means you must finish course b before course a. Return True
    if it is possible to finish every course (i.e. the prerequisites contain no cycle).

Examples:
    can_finish(2, [[1, 0]]) -> True
    can_finish(2, [[1, 0], [0, 1]]) -> False

Constraints:
    - 1 <= num_courses <= 2000
    - 0 <= len(prerequisites) <= 5000
    - All pairs are distinct, a != b

Target complexity: O(V + E) time, O(V + E) space
Hint: Build the graph and look for a cycle: a DFS that revisits a node still on its current path.
"""


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((2, [[1, 0]]), True),
        ((2, [[1, 0], [0, 1]]), False),
        ((1, []), True),
        ((3, [[0, 1], [1, 2], [2, 0]]), False),
        ((5, [[1, 4], [2, 4], [3, 1], [3, 2]]), True),
        ((3, [[1, 0], [1, 2], [0, 1]]), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = can_finish(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  can_finish{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

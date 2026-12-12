"""
Course Schedule II  [Medium]  LeetCode #210
https://leetcode.com/problems/course-schedule-ii/
Pattern: Topological sort (Kahn's BFS or DFS postorder)

Prompt:
    Same setup as Course Schedule: num_courses courses, and [a, b] means b must
    be taken before a. Return an order in which you can take ALL courses.
    If several orders work, any one is accepted (the tests validate your order).
    If it is impossible, return an empty list.

Examples:
    find_order(2, [[1, 0]]) -> [0, 1]
    find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) -> [0, 1, 2, 3]   # or [0, 2, 1, 3]
    find_order(1, []) -> [0]
    find_order(2, [[0, 1], [1, 0]]) -> []

Constraints:
    - 1 <= num_courses <= 2000
    - 0 <= len(prerequisites) <= num_courses * (num_courses - 1)
    - All pairs are distinct, a != b

Target complexity: O(V + E) time, O(V + E) space
Hint: Repeatedly take a course with zero remaining prerequisites (in-degree 0) and update its dependents.
"""


def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def _is_valid_order(n: int, prereqs: list[list[int]], order: list[int]) -> bool:
    """Valid iff order is a permutation of 0..n-1 that respects every prerequisite."""
    if sorted(order) != list(range(n)):
        return False
    pos = {course: i for i, course in enumerate(order)}
    return all(pos[b] < pos[a] for a, b in prereqs)


def run_tests() -> bool:
    cases = [
        ((2, [[1, 0]]), [0, 1]),
        ((4, [[1, 0], [2, 0], [3, 1], [3, 2]]), [0, 1, 2, 3]),
        ((1, []), [0]),
        ((2, [[0, 1], [1, 0]]), []),
        ((3, [[0, 1], [1, 2], [2, 0]]), []),
        ((3, []), [0, 1, 2]),
        ((6, [[5, 4], [4, 3], [3, 2], [2, 1], [1, 0], [0, 5]]), []),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = find_order(*args)
            # expected [] means impossible; otherwise expected is just one valid example
            ok = got == [] if expected == [] else _is_valid_order(args[0], args[1], got)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  find_order{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

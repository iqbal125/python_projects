"""
Merge Intervals  [Medium]  LeetCode #56
https://leetcode.com/problems/merge-intervals/
Pattern: Sort by start, then sweep

Prompt:
    Given a list of [start, end] intervals in any order, merge every group of
    overlapping intervals (touching endpoints count as overlapping) and return the
    resulting non-overlapping intervals. Output order does not matter (tests sort it).

Examples:
    merge([[1, 3], [2, 6], [8, 10], [15, 18]]) -> [[1, 6], [8, 10], [15, 18]]
    merge([[1, 4], [4, 5]]) -> [[1, 5]]

Constraints:
    - 1 <= len(intervals) <= 10^4
    - 0 <= start <= end <= 10^4

Target complexity: O(n log n) time, O(n) space
Hint: After sorting by start, an interval overlaps the last merged one iff its start <= that end.
"""


def merge(intervals: list[list[int]]) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[1, 3], [2, 6], [8, 10], [15, 18]],), [[1, 6], [8, 10], [15, 18]]),
        (([[1, 4], [4, 5]],), [[1, 5]]),
        (([[1, 4], [0, 4]],), [[0, 4]]),
        (([[1, 4], [2, 3]],), [[1, 4]]),
        (([[5, 6]],), [[5, 6]]),
        (([[8, 10], [1, 3], [2, 6]],), [[1, 6], [8, 10]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = merge(*args)
            ok = isinstance(got, list) and sorted(got) == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  merge{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

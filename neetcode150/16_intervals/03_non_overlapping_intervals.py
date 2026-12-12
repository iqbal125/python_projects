"""
Non-overlapping Intervals  [Medium]  LeetCode #435
https://leetcode.com/problems/non-overlapping-intervals/
Pattern: Greedy (keep the interval that ends earliest)

Prompt:
    Return the minimum number of intervals you must delete so that the remaining
    intervals don't overlap. Intervals that only touch at an endpoint (like [1, 2] and
    [2, 3]) do NOT overlap.

Examples:
    erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) -> 1
    erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]) -> 2
    erase_overlap_intervals([[1, 2], [2, 3]]) -> 0

Constraints:
    - 1 <= len(intervals) <= 10^5
    - -5 * 10^4 <= start < end <= 5 * 10^4

Target complexity: O(n log n) time, O(1) extra space
Hint: When two intervals clash, throw away the one that ends later.
"""


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[1, 2], [2, 3], [3, 4], [1, 3]],), 1),
        (([[1, 2], [1, 2], [1, 2]],), 2),
        (([[1, 2], [2, 3]],), 0),
        (([[1, 100], [11, 22], [1, 11], [2, 12]],), 2),
        (([[0, 1]],), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = erase_overlap_intervals(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  erase_overlap_intervals{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

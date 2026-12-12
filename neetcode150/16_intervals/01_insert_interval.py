"""
Insert Interval  [Medium]  LeetCode #57
https://leetcode.com/problems/insert-interval/
Pattern: Interval sweep (before / overlap / after)

Prompt:
    intervals is a list of non-overlapping [start, end] intervals sorted by start. Insert
    new_interval so the result is still sorted and non-overlapping, merging wherever
    needed. Intervals that touch (one ends where another starts) count as overlapping.
    Return the resulting list.

Examples:
    insert([[1, 3], [6, 9]], [2, 5]) -> [[1, 5], [6, 9]]
    insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) -> [[1, 2], [3, 10], [12, 16]]

Constraints:
    - 0 <= len(intervals) <= 10^4
    - intervals sorted by start and non-overlapping
    - 0 <= start <= end <= 10^5

Target complexity: O(n) time, O(n) space
Hint: Copy intervals entirely before the new one, merge the overlapping ones, copy the rest.
"""


def insert(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]]),
        (([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]), [[1, 2], [3, 10], [12, 16]]),
        (([], [5, 7]), [[5, 7]]),
        (([[1, 5]], [6, 8]), [[1, 5], [6, 8]]),
        (([[3, 5]], [1, 2]), [[1, 2], [3, 5]]),
        (([[1, 5]], [2, 3]), [[1, 5]]),
        (([[1, 5]], [5, 7]), [[1, 7]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = insert(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  insert{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

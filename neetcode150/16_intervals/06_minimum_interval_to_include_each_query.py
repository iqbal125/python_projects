"""
Minimum Interval to Include Each Query  [Hard]  LeetCode #1851
https://leetcode.com/problems/minimum-interval-to-include-each-query/
Pattern: Sort queries offline + min-heap by interval size

Prompt:
    Each interval [left, right] (inclusive) has size right - left + 1. For each value
    q in queries, find the smallest-size interval with left <= q <= right and report its
    size, or -1 if no interval contains q. Return the answers in the same order as
    queries.

Examples:
    min_interval([[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]) -> [3, 3, 1, 4]
    min_interval([[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22]) -> [2, -1, 4, 6]

Constraints:
    - 1 <= len(intervals), len(queries) <= 10^5
    - 1 <= left <= right <= 10^7
    - 1 <= queries[j] <= 10^7

Target complexity: O((n + q) log(n + q)) time, O(n + q) space
Hint: Process queries in sorted order; push intervals that have started, pop ones that already ended.
"""


def min_interval(intervals: list[list[int]], queries: list[int]) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]), [3, 3, 1, 4]),
        (([[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22]), [2, -1, 4, 6]),
        (([[1, 1]], [1, 2]), [1, -1]),
        (([[5, 10]], [10, 5, 4]), [6, 6, -1]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = min_interval(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  min_interval{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

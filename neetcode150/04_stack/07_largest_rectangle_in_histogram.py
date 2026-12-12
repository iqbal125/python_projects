"""
Largest Rectangle in Histogram  [Hard]  LeetCode #84
https://leetcode.com/problems/largest-rectangle-in-histogram/
Pattern: Monotonic increasing stack

Prompt:
    `heights[i]` is the height of a histogram bar of width 1. Return the area of the
    largest axis-aligned rectangle that fits entirely inside the histogram.

Examples:
    largest_rectangle_area([2, 1, 5, 6, 2, 3]) -> 10   # bars 5 and 6, height 5
    largest_rectangle_area([2, 4]) -> 4

Constraints:
    - 1 <= len(heights) <= 10^5
    - 0 <= heights[i] <= 10^4

Target complexity: O(n) time, O(n) space
Hint: When a bar is popped from an increasing stack, you know exactly how far it extends left and right.
"""


def largest_rectangle_area(heights: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 1, 5, 6, 2, 3],), 10),
        (([2, 4],), 4),
        (([1],), 1),
        (([2, 2, 2],), 6),
        (([6, 2, 5, 4, 5, 1, 6],), 12),
        (([0, 0],), 0),
        (([2, 1, 2],), 3),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = largest_rectangle_area(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  largest_rectangle_area{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

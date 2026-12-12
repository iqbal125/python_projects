"""
Trapping Rain Water  [Hard]  LeetCode #42
https://leetcode.com/problems/trapping-rain-water/
Pattern: Two pointers with running maxima (or prefix/suffix max)

Prompt:
    `height` describes an elevation map made of bars that are each 1 unit wide. After
    rain, water collects in the dips between bars. Return the total units of water
    trapped.

Examples:
    trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) -> 6
    trap([4, 2, 0, 3, 2, 5]) -> 9

Constraints:
    - 1 <= len(height) <= 2 * 10^4
    - 0 <= height[i] <= 10^5

Target complexity: O(n) time, O(1) space
Hint: Water above bar i = min(tallest to its left, tallest to its right) - height[i].
"""


def trap(height: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],), 6),
        (([4, 2, 0, 3, 2, 5],), 9),
        (([1],), 0),
        (([3, 0, 3],), 3),
        (([5, 4, 3, 2, 1],), 0),
        (([2, 0, 1, 0, 3],), 5),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = trap(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  trap{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

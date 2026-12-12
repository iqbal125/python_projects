"""
Container With Most Water  [Medium]  LeetCode #11
https://leetcode.com/problems/container-with-most-water/
Pattern: Two pointers (greedy shrink)

Prompt:
    `height[i]` is the height of a vertical line drawn at x = i. Any two lines plus the
    x-axis form a container holding (distance between the lines) * (the shorter line's
    height) units of water. Return the largest amount of water any container can hold.
    (Lines can't be tilted.)

Examples:
    max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) -> 49
    max_area([1, 1]) -> 1

Constraints:
    - 2 <= len(height) <= 10^5
    - 0 <= height[i] <= 10^4

Target complexity: O(n) time, O(1) space
Hint: Start with the widest container; moving the taller wall inward can never help.
"""


def max_area(height: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49),
        (([1, 1],), 1),
        (([4, 3, 2, 1, 4],), 16),
        (([1, 2, 1],), 2),
        (([2, 3, 4, 5, 18, 17, 6],), 17),
        (([0, 0],), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = max_area(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  max_area{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

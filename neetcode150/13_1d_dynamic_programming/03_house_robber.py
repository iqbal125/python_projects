"""
House Robber  [Medium]  LeetCode #198
https://leetcode.com/problems/house-robber/
Pattern: 1D DP (take / skip)

Prompt:
    Houses on a street hold nums[i] money each. You can rob any set of houses as long as
    no two chosen houses are next to each other. Return the largest total you can take.

Examples:
    rob([1, 2, 3, 1]) -> 4       # houses 0 and 2
    rob([2, 7, 9, 3, 1]) -> 12   # houses 0, 2 and 4

Constraints:
    - 1 <= len(nums) <= 100
    - 0 <= nums[i] <= 400

Target complexity: O(n) time, O(1) space
Hint: At each house choose the better of: skip it, or rob it plus the best answer two houses back.
"""


def rob(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 1],), 4),
        (([2, 7, 9, 3, 1],), 12),
        (([5],), 5),
        (([2, 1, 1, 2],), 4),
        (([0, 0],), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = rob(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  rob{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

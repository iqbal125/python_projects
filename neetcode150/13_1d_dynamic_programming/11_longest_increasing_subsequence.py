"""
Longest Increasing Subsequence  [Medium]  LeetCode #300
https://leetcode.com/problems/longest-increasing-subsequence/
Pattern: 1D DP / patience sorting with binary search

Prompt:
    Return the length of the longest strictly increasing subsequence of nums. A
    subsequence keeps the original order but may skip elements.

Examples:
    length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) -> 4   # e.g. [2, 3, 7, 101]
    length_of_lis([7, 7, 7, 7]) -> 1

Constraints:
    - 1 <= len(nums) <= 2500
    - -10^4 <= nums[i] <= 10^4

Target complexity: O(n^2) time DP, or O(n log n) with binary search; O(n) space
Hint: dp[i] = 1 + max(dp[j]) for j < i with nums[j] < nums[i].
"""


def length_of_lis(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([10, 9, 2, 5, 3, 7, 101, 18],), 4),
        (([0, 1, 0, 3, 2, 3],), 4),
        (([7, 7, 7, 7],), 1),
        (([5],), 1),
        (([4, 10, 4, 3, 8, 9],), 3),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = length_of_lis(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  length_of_lis{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

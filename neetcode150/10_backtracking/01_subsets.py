"""
Subsets  [Medium]  LeetCode #78
https://leetcode.com/problems/subsets/
Pattern: Backtracking (include / exclude)

Prompt:
    Given a list of DISTINCT integers, return every possible subset (the power
    set), including the empty subset. No duplicate subsets. Any order is fine,
    both for the subsets and within each subset (the tests normalize).

Examples:
    subsets([1, 2, 3]) -> [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    subsets([0]) -> [[], [0]]

Constraints:
    - 1 <= len(nums) <= 10
    - -10 <= nums[i] <= 10, all values distinct

Target complexity: O(n * 2^n) time, O(n) extra space (excluding output)
Hint: At each index decide: take nums[i] or skip it, then recurse on i + 1.
"""


def subsets(nums: list[int]) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def _norm(lists: list[list[int]]) -> list[list[int]]:
    """Order-insensitive form: sort each combination, then sort the outer list."""
    return sorted(sorted(x) for x in lists)


def run_tests() -> bool:
    cases = [
        (([1, 2, 3],), [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]),
        (([0],), [[], [0]]),
        (([1, 2],), [[], [1], [2], [1, 2]]),
        (([5, -1, 0],), [[], [5], [-1], [0], [5, -1], [5, 0], [-1, 0], [5, -1, 0]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = subsets(*args)
            ok = _norm(got) == _norm(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  subsets{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

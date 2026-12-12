"""
Permutations  [Medium]  LeetCode #46
https://leetcode.com/problems/permutations/
Pattern: Backtracking (used set / swapping)

Prompt:
    Given a list of DISTINCT integers, return every possible ordering
    (permutation) of them. The permutations may be returned in any order
    (tests sort the outer list; each permutation's own order obviously matters).

Examples:
    permute([1, 2, 3]) -> [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    permute([0, 1]) -> [[0, 1], [1, 0]]
    permute([1]) -> [[1]]

Constraints:
    - 1 <= len(nums) <= 6
    - -10 <= nums[i] <= 10, all distinct

Target complexity: O(n * n!) time, O(n) extra space
Hint: Build the permutation one slot at a time, choosing any number not used yet.
"""

import copy


def permute(nums: list[int]) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def _norm(lists: list[list]) -> list[list]:
    """Outer order does not matter (inner order does), so sort only the outer list."""
    return sorted(list(x) for x in lists)


def run_tests() -> bool:
    cases = [
        (([1, 2, 3],), [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
        (([0, 1],), [[0, 1], [1, 0]]),
        (([1],), [[1]]),
        (([-1, 5],), [[-1, 5], [5, -1]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = permute(*copy.deepcopy(args))
            ok = _norm(got) == _norm(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  permute{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

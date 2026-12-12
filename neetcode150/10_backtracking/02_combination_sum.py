"""
Combination Sum  [Medium]  LeetCode #39
https://leetcode.com/problems/combination-sum/
Pattern: Backtracking (reuse allowed, non-decreasing index)

Prompt:
    Given a list of DISTINCT positive integers (candidates) and a target, return
    all unique combinations of candidates that add up to target. Each candidate
    may be used any number of times. Two combinations are the same if they use
    the same numbers with the same counts. Any order is fine (tests normalize);
    return [] if none exist.

Examples:
    combination_sum([2, 3, 6, 7], 7) -> [[2, 2, 3], [7]]
    combination_sum([2, 3, 5], 8) -> [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    combination_sum([2], 1) -> []

Constraints:
    - 1 <= len(candidates) <= 30, 2 <= candidates[i] <= 40, all distinct
    - 1 <= target <= 40

Target complexity: O(2^t) roughly (t = target / min candidate), O(t) recursion depth
Hint: Recurse with a start index so you only pick candidates at or after the current one: no permuted duplicates.
"""

import copy


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def _norm(lists: list[list[int]]) -> list[list[int]]:
    """Order-insensitive form: sort each combination, then sort the outer list."""
    return sorted(sorted(x) for x in lists)


def run_tests() -> bool:
    cases = [
        (([2, 3, 6, 7], 7), [[2, 2, 3], [7]]),
        (([2, 3, 5], 8), [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
        (([2], 1), []),
        (([1], 2), [[1, 1]]),
        (([8, 7, 4, 3], 11), [[3, 4, 4], [3, 8], [4, 7]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = combination_sum(*copy.deepcopy(args))
            ok = _norm(got) == _norm(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  combination_sum{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

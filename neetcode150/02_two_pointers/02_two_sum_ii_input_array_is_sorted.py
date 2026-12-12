"""
Two Sum II - Input Array Is Sorted  [Medium]  LeetCode #167
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Pattern: Two pointers (converging)

Prompt:
    `numbers` is sorted in non-decreasing order and is 1-indexed for this problem. Find
    the two different positions whose values sum to `target` and return them as [index1,
    index2] with 1 <= index1 < index2. Exactly one solution exists. Use only O(1) extra
    space.

Examples:
    two_sum_sorted([2, 7, 11, 15], 9) -> [1, 2]
    two_sum_sorted([2, 3, 4], 6) -> [1, 3]
    two_sum_sorted([-1, 0], -1) -> [1, 2]

Constraints:
    - 2 <= len(numbers) <= 3 * 10^4
    - -1000 <= numbers[i], target <= 1000
    - numbers is sorted ascending
    - Exactly one solution exists

Target complexity: O(n) time, O(1) space
Hint: If the current sum is too small, which pointer can make it bigger?
"""


def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 7, 11, 15], 9), [1, 2]),
        (([2, 3, 4], 6), [1, 3]),
        (([-1, 0], -1), [1, 2]),
        (([1, 2, 3, 4, 4, 9, 56, 90], 8), [4, 5]),
        (([5, 25, 75], 100), [2, 3]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = two_sum_sorted(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  two_sum_sorted{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

"""
3Sum  [Medium]  LeetCode #15
https://leetcode.com/problems/3sum/
Pattern: Sort + two pointers

Prompt:
    Given a list of integers `nums`, return every distinct triplet [a, b, c] made from
    three different positions with a + b + c == 0. The result must not contain the same
    triplet twice. Any order is fine - both the order of triplets and the order inside
    each triplet.

Examples:
    three_sum([-1, 0, 1, 2, -1, -4]) -> [[-1, -1, 2], [-1, 0, 1]]
    three_sum([0, 1, 1]) -> []
    three_sum([0, 0, 0]) -> [[0, 0, 0]]

Constraints:
    - 3 <= len(nums) <= 3000
    - -10^5 <= nums[i] <= 10^5

Target complexity: O(n^2) time, O(1) extra space (besides sorting/output)
Hint: Sort, fix the first number, then run Two Sum II on the rest - and skip repeated values.
"""


def three_sum(nums: list[int]) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([-1, 0, 1, 2, -1, -4],), [[-1, -1, 2], [-1, 0, 1]]),
        (([0, 1, 1],), []),
        (([0, 0, 0],), [[0, 0, 0]]),
        (([0, 0, 0, 0],), [[0, 0, 0]]),
        (([-2, 0, 1, 1, 2],), [[-2, 0, 2], [-2, 1, 1]]),
        (([3, -2, 1, 0],), []),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = three_sum(*args)
            ok = got is not None and sorted(sorted(g) for g in got) == sorted(sorted(g) for g in expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  three_sum{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

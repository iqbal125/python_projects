"""
Jump Game  [Medium]  LeetCode #55
https://leetcode.com/problems/jump-game/
Pattern: Greedy (furthest reach)

Prompt:
    You start at index 0. nums[i] is the maximum jump length from index i (you may jump
    any distance from 0 up to nums[i]). Return True if you can reach the last index.

Examples:
    can_jump([2, 3, 1, 1, 4]) -> True
    can_jump([3, 2, 1, 0, 4]) -> False   # always stuck at index 3

Constraints:
    - 1 <= len(nums) <= 10^4
    - 0 <= nums[i] <= 10^5

Target complexity: O(n) time, O(1) space
Hint: Walk backwards moving a 'goal' index left whenever the current index can reach it.
"""


def can_jump(nums: list[int]) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 3, 1, 1, 4],), True),
        (([3, 2, 1, 0, 4],), False),
        (([0],), True),
        (([2, 0, 0],), True),
        (([0, 1],), False),
        (([1, 0, 1, 0],), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = can_jump(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  can_jump{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

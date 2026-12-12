"""
Jump Game II  [Medium]  LeetCode #45
https://leetcode.com/problems/jump-game-ii/
Pattern: Greedy BFS by levels (window of reachable indices)

Prompt:
    Same setup as Jump Game, but the last index is guaranteed to be reachable. Return
    the minimum number of jumps needed to get from index 0 to the last index.

Examples:
    jump([2, 3, 1, 1, 4]) -> 2   # 0 -> 1 -> 4
    jump([2, 3, 0, 1, 4]) -> 2

Constraints:
    - 1 <= len(nums) <= 10^4
    - 0 <= nums[i] <= 1000
    - the last index is always reachable

Target complexity: O(n) time, O(1) space
Hint: Treat each jump count as a BFS level: the window [l, r] of indices reachable in k jumps.
"""


def jump(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 3, 1, 1, 4],), 2),
        (([2, 3, 0, 1, 4],), 2),
        (([0],), 0),
        (([1, 2],), 1),
        (([1, 1, 1, 1],), 3),
        (([10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0],), 1),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = jump(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  jump{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

"""
Sliding Window Maximum  [Hard]  LeetCode #239
https://leetcode.com/problems/sliding-window-maximum/
Pattern: Monotonic deque

Prompt:
    A window of size `k` starts at the left end of `nums` and slides right one position
    at a time until it reaches the right end. Return a list holding the maximum inside
    the window at each position (len(nums) - k + 1 values).

Examples:
    max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) -> [3, 3, 5, 5, 6, 7]
    max_sliding_window([1], 1) -> [1]

Constraints:
    - 1 <= len(nums) <= 10^5
    - -10^4 <= nums[i] <= 10^4
    - 1 <= k <= len(nums)

Target complexity: O(n) time, O(k) space
Hint: Keep a deque of indices with decreasing values; its front is always the current max.
"""


def max_sliding_window(nums: list[int], k: int) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]),
        (([1], 1), [1]),
        (([1, -1], 1), [1, -1]),
        (([9, 11], 2), [11]),
        (([4, -2], 2), [4]),
        (([7, 2, 4], 2), [7, 4]),
        (([1, 3, 1, 2, 0, 5], 3), [3, 3, 2, 5]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = max_sliding_window(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  max_sliding_window{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

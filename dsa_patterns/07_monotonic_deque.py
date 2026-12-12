"""
Monotonic Deque

When to use (signals in the problem statement):
    - "Maximum / minimum of every sliding window of size k"
    - Sliding window where you need the window's max/min in O(1) as it moves
    - DP where dp[i] = max(dp[j]) + something for j in a sliding range [i-k, i-1]
    - "Shortest subarray with sum >= k" with negatives (deque over prefix sums)
Core idea:
    A deque of indices whose values are monotonic (decreasing for max). The front is
    always the current window's max. Before pushing a new index, pop from the BACK
    every index whose value is <= the new one (they can never be the max again).
    Pop from the FRONT when the index slides out of the window.
Complexity: O(n) time (each index added/removed once), O(k) space
Common pitfalls:
    - Storing values instead of indices (then you can't tell when they leave the window)
    - Recording the answer before the first window is full (check i >= k - 1)
    - Using a list with pop(0) -> O(n); use collections.deque
Practice (NeetCode 150): Sliding Window Maximum; (related) Jump Game VI,
    Constrained Subsequence Sum, Shortest Subarray with Sum at Least K
"""
from collections import deque


# ---------------------------------------------------------------------------
# TEMPLATE: sliding window maximum
# ---------------------------------------------------------------------------
def max_sliding_window(nums: list[int], k: int) -> list[int]:
    dq: deque[int] = deque()                # indices; nums[dq] strictly decreasing
    result: list[int] = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:     # 1. drop smaller values from the back
            dq.pop()
        dq.append(i)                        # 2. add current index
        if dq[0] <= i - k:                  # 3. front fell out of window [i-k+1, i]
            dq.popleft()
        if i >= k - 1:                      # 4. window is full -> front is the max
            result.append(nums[dq[0]])
    return result


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def min_sliding_window(nums: list[int], k: int) -> list[int]:
    """Same thing with the comparison flipped (increasing deque)."""
    dq: deque[int] = deque()
    result: list[int] = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] >= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


def max_result_jump_game_vi(nums: list[int], k: int) -> int:
    """Jump Game VI: dp[i] = nums[i] + max(dp[i-k..i-1]); deque keeps that max."""
    dp = [0] * len(nums)
    dp[0] = nums[0]
    dq: deque[int] = deque([0])
    for i in range(1, len(nums)):
        if dq[0] < i - k:                   # out of jump range
            dq.popleft()
        dp[i] = nums[i] + dp[dq[0]]
        while dq and dp[dq[-1]] <= dp[i]:
            dq.pop()
        dq.append(i)
    return dp[-1]


def shortest_subarray_sum_at_least_k(nums: list[int], k: int) -> int:
    """Works with negatives: increasing deque of prefix-sum indices."""
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    best = len(nums) + 1
    dq: deque[int] = deque()
    for j, pj in enumerate(prefix):
        while dq and pj - prefix[dq[0]] >= k:   # front gives a valid subarray; shrink
            best = min(best, j - dq.popleft())
        while dq and prefix[dq[-1]] >= pj:      # larger earlier prefix is never better
            dq.pop()
        dq.append(j)
    return best if best <= len(nums) else -1


if __name__ == "__main__":
    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_sliding_window([1], 1) == [1]
    assert min_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [-1, -3, -3, -3, 3, 3]
    assert max_result_jump_game_vi([1, -1, -2, 4, -7, 3], 2) == 7
    assert max_result_jump_game_vi([10, -5, -2, 4, 0, 3], 3) == 17
    assert shortest_subarray_sum_at_least_k([2, -1, 2], 3) == 3
    assert shortest_subarray_sum_at_least_k([1, 2], 4) == -1
    print("07_monotonic_deque.py: all examples passed")

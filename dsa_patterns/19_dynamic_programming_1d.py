"""
Dynamic Programming (1D)

When to use (signals in the problem statement):
    - "Number of ways", "minimum cost", "maximum profit", "can you reach / form"
    - Choices at each step, and the best result for a prefix depends on smaller prefixes
    - Brute-force recursion recomputes the same subproblems (overlapping subproblems)
    - Greedy fails on a small counterexample
Core idea:
    1. Define the state: dp[i] = answer for the first i items / ending at i / amount i.
    2. Write the recurrence (transition) from smaller states.
    3. Base cases. 4. Order of evaluation. 5. Where is the answer?
    Workflow: write top-down recursion + @cache -> convert to a bottom-up table ->
    notice dp[i] only uses the last few states -> keep just those variables.
Complexity: (#states) x (work per state); usually O(n) or O(n * k)
Common pitfalls:
    - @cache on deep recursion hits Python's recursion limit (~1000) -> go bottom-up
    - Wrong base case for "number of ways" (dp[0] = 1, the empty way)
    - Initializing min-problems with 0 instead of infinity
Practice (NeetCode 150): Climbing Stairs, Min Cost Climbing Stairs, House Robber,
    House Robber II, Longest Palindromic Substring, Palindromic Substrings, Decode Ways,
    Coin Change, Maximum Product Subarray, Word Break, Longest Increasing Subsequence,
    Partition Equal Subset Sum
"""
import bisect
from functools import cache


# ---------------------------------------------------------------------------
# TEMPLATE: one problem three ways -- House Robber
#   dp[i] = max money robbing houses[:i]
#   dp[i] = max(dp[i-1]          (skip house i-1),
#               dp[i-2] + h[i-1]) (rob house i-1)
# ---------------------------------------------------------------------------
def rob_top_down(houses: list[int]) -> int:
    @cache                                    # memoize: each i computed once
    def best(i: int) -> int:                  # best from houses[i:]
        if i >= len(houses):                  # base case: no houses left
            return 0
        return max(best(i + 1),               # skip i
                   houses[i] + best(i + 2))   # rob i, must skip i+1
    return best(0)


def rob_bottom_up(houses: list[int]) -> int:
    n = len(houses)
    dp = [0] * (n + 1)                        # dp[i] = best for first i houses
    if n:
        dp[1] = houses[0]
    for i in range(2, n + 1):                 # fill in increasing order of i
        dp[i] = max(dp[i - 1], dp[i - 2] + houses[i - 1])
    return dp[n]


def rob_optimized(houses: list[int]) -> int:
    prev2 = prev1 = 0                         # dp[i-2], dp[i-1]
    for h in houses:
        prev2, prev1 = prev1, max(prev1, prev2 + h)
    return prev1


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def climb_stairs(n: int) -> int:
    """Ways to reach step n taking 1 or 2 steps (Fibonacci)."""
    a, b = 1, 1                               # ways(0), ways(1)
    for _ in range(n - 1):
        a, b = b, a + b
    return b


def coin_change(coins: list[int], amount: int) -> int:
    """dp[a] = min coins to make a. Unbounded choices -> loop amounts outer."""
    INF = amount + 1                          # larger than any valid answer
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != INF else -1


def word_break(s: str, words: list[str]) -> bool:
    """dp[i] = s[:i] can be segmented."""
    wordset = set(words)
    dp = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        dp[i] = any(dp[j] and s[j:i] in wordset for j in range(i))
    return dp[-1]


def lis_quadratic(nums: list[int]) -> int:
    """dp[i] = LIS ending at i. O(n^2)."""
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp, default=0)


def lis_n_log_n(nums: list[int]) -> int:
    """tails[k] = smallest tail of any increasing subsequence of length k+1.
    tails stays sorted, so binary-search where each x goes."""
    tails: list[int] = []
    for x in nums:
        i = bisect.bisect_left(tails, x)      # bisect_left -> strictly increasing
        if i == len(tails):
            tails.append(x)                   # extends the longest subsequence
        else:
            tails[i] = x                      # better (smaller) tail for length i+1
    return len(tails)


if __name__ == "__main__":
    for houses, want in [([1, 2, 3, 1], 4), ([2, 7, 9, 3, 1], 12), ([], 0), ([5], 5)]:
        assert rob_top_down(houses) == rob_bottom_up(houses) == rob_optimized(houses) == want
    assert [climb_stairs(n) for n in range(1, 6)] == [1, 2, 3, 5, 8]
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert word_break("leetcode", ["leet", "code"])
    assert not word_break("catsandog", ["cats", "dog", "sand", "and", "cat"])
    for nums, want in [([10, 9, 2, 5, 3, 7, 101, 18], 4), ([0, 1, 0, 3, 2, 3], 4),
                       ([7, 7, 7, 7], 1), ([], 0)]:
        assert lis_quadratic(nums) == lis_n_log_n(nums) == want
    print("19_dynamic_programming_1d.py: all examples passed")

"""
Dynamic Programming (2D)

When to use (signals in the problem statement):
    - Two sequences compared ("common subsequence", "edit distance", "interleaving")
    - Grid movement with counts/costs ("unique paths", "minimum path sum")
    - Choose items under a capacity ("knapsack", "target sum", "partition subset")
    - State naturally needs two indices: (i, j), (item, capacity), (left, right)
Core idea:
    dp[i][j] = answer for prefixes s1[:i], s2[:j] (or cell (i, j), or first i items
    with capacity j). Fill so that dependencies are computed first. Often only the
    previous row is needed -> compress to 1D.
    KNAPSACK LOOP ORDER (1D compressed, dp[c] = best with capacity c):
      0/1 knapsack (each item once):   capacity loop goes DOWN (high -> low)
          so dp[c - w] still holds the PREVIOUS item's row (item not yet used).
      Unbounded (reuse items):         capacity loop goes UP (low -> high)
          so dp[c - w] may already include this item -> reuse allowed.
Complexity: O(m * n) time; O(m * n) or O(n) space with row compression
Common pitfalls:
    - Off-by-one with the extra empty-prefix row/column
    - Wrong capacity loop direction in 1D knapsack (silently changes the problem)
    - Counting combinations vs permutations in coin change II: items OUTER loop
      counts combinations; amount OUTER loop counts ordered sequences
Practice (NeetCode 150): Unique Paths, Longest Common Subsequence, Best Time to Buy and
    Sell Stock with Cooldown, Coin Change II, Target Sum, Interleaving String,
    Longest Increasing Path in a Matrix, Distinct Subsequences, Edit Distance,
    Burst Balloons, Regular Expression Matching
"""


# ---------------------------------------------------------------------------
# TEMPLATE: two-sequence DP (Longest Common Subsequence)
# ---------------------------------------------------------------------------
def lcs(a: str, b: str) -> int:
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]   # 1. row/col 0 = empty prefix
    for i in range(1, m + 1):                    # 2. fill top-left -> bottom-right
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:             # 3. chars match -> extend diagonal
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:                                # 4. drop one char from either side
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]                              # 5. answer for full strings


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def unique_paths(m: int, n: int) -> int:
    """Grid paths moving right/down; one row compressed: row[j] += row[j-1]."""
    row = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            row[j] += row[j - 1]                 # from above (old row[j]) + from left
    return row[-1]


def unique_paths_with_obstacles(grid: list[list[int]]) -> int:
    n = len(grid[0])
    row = [0] * n
    row[0] = 1
    for r in grid:
        for j in range(n):
            if r[j] == 1:
                row[j] = 0                       # blocked cell: no paths through it
            elif j > 0:
                row[j] += row[j - 1]
    return row[-1]


def edit_distance(a: str, b: str) -> int:
    """dp[i][j] = min ops to turn a[:i] into b[:j]."""
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i                             # delete all i chars
    for j in range(n + 1):
        dp[0][j] = j                             # insert all j chars
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j],      # delete a[i-1]
                                   dp[i][j - 1],      # insert b[j-1]
                                   dp[i - 1][j - 1])  # replace
    return dp[m][n]


def knapsack_01(weights: list[int], values: list[int], capacity: int) -> int:
    """Each item at most once -> capacity loop DOWNWARD."""
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):     # high -> low: dp[c-w] is "before this item"
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


def knapsack_unbounded(weights: list[int], values: list[int], capacity: int) -> int:
    """Unlimited copies -> capacity loop UPWARD."""
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(w, capacity + 1):         # low -> high: dp[c-w] may include this item
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


def can_partition(nums: list[int]) -> bool:
    """0/1 knapsack on booleans: can a subset sum to total/2?"""
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    dp = [True] + [False] * target
    for x in nums:
        for c in range(target, x - 1, -1):
            dp[c] = dp[c] or dp[c - x]
    return dp[target]


def coin_change_ways(coins: list[int], amount: int) -> int:
    """Coin Change II (combinations): coins OUTER, amounts ascending (unbounded)."""
    dp = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            dp[a] += dp[a - c]
    return dp[amount]


if __name__ == "__main__":
    assert lcs("abcde", "ace") == 3 and lcs("abc", "def") == 0
    assert unique_paths(3, 7) == 28 and unique_paths(3, 2) == 3
    assert unique_paths_with_obstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert edit_distance("horse", "ros") == 3
    assert edit_distance("intention", "execution") == 5
    assert edit_distance("", "abc") == 3
    w, v = [1, 3, 4, 5], [1, 4, 5, 7]
    assert knapsack_01(w, v, 7) == 9            # items 3 + 4
    assert knapsack_unbounded(w, v, 7) == 9     # e.g. 3+4 or 1+1+5 ... best is 9
    assert knapsack_01([2], [3], 6) == 3        # only one copy
    assert knapsack_unbounded([2], [3], 6) == 9 # three copies
    assert can_partition([1, 5, 11, 5]) and not can_partition([1, 2, 3, 5])
    assert coin_change_ways([1, 2, 5], 5) == 4
    print("20_dynamic_programming_2d.py: all examples passed")

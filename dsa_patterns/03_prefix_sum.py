"""
Prefix Sum

When to use (signals in the problem statement):
    - Many "sum of range [i, j]" queries on a static array
    - "Number of subarrays whose sum equals k" (esp. with NEGATIVE numbers)
    - "Product of array except self" (prefix/suffix products)
    - Many range-UPDATE operations then one read -> difference array
    - 2D: sum of a sub-rectangle
Core idea:
    prefix[i] = sum(nums[:i]), so sum(nums[i:j]) = prefix[j] - prefix[i].
    Subarray sum == k  <=>  prefix[j] - prefix[i] == k  <=>  look up prefix[j] - k
    in a hashmap of previously seen prefix sums.
Complexity: O(n) build, O(1) per query; 2D O(R*C) build, O(1) per query
Common pitfalls:
    - Off-by-one: use a leading 0 (prefix has length n + 1)
    - Seed the hashmap with {0: 1} so subarrays starting at index 0 count
    - Insert the current prefix into the map AFTER querying it
Practice (NeetCode 150): Product of Array Except Self, (related) Subarray Sum Equals K,
    Range Sum Query 2D, Continuous Subarray Sum
"""
from collections import defaultdict
from itertools import accumulate


# ---------------------------------------------------------------------------
# TEMPLATE: 1D prefix sums with a leading zero
# ---------------------------------------------------------------------------
def build_prefix(nums: list[int]) -> list[int]:
    prefix = [0] * (len(nums) + 1)          # 1. prefix[0] = 0 (empty prefix)
    for i, x in enumerate(nums):
        prefix[i + 1] = prefix[i] + x       # 2. prefix[i+1] = sum(nums[0..i])
    return prefix                           #    same as [0, *accumulate(nums)]


def range_sum(prefix: list[int], i: int, j: int) -> int:
    """Sum of nums[i..j] inclusive."""
    return prefix[j + 1] - prefix[i]        # 3. subtract the prefix before i


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def subarray_sum_equals_k(nums: list[int], k: int) -> int:
    """Count subarrays summing to k. Works with negatives (sliding window does not)."""
    seen: dict[int, int] = defaultdict(int)
    seen[0] = 1                             # empty prefix -> subarrays starting at 0
    running = count = 0
    for x in nums:
        running += x
        count += seen[running - k]          # earlier prefixes p with running - p == k
        seen[running] += 1                  # add AFTER querying
    return count


def product_except_self(nums: list[int]) -> list[int]:
    """Prefix product from the left times suffix product from the right, O(1) extra."""
    n = len(nums)
    out = [1] * n
    left = 1
    for i in range(n):
        out[i] = left                       # product of everything before i
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        out[i] *= right                     # times product of everything after i
        right *= nums[i]
    return out


class Matrix2DSum:
    """Range Sum Query 2D - Immutable. P[r+1][c+1] = sum of grid[0..r][0..c]."""

    def __init__(self, grid: list[list[int]]):
        rows, cols = len(grid), len(grid[0])
        self.P = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows):
            for c in range(cols):
                # inclusion-exclusion: top + left - overlap + cell
                self.P[r + 1][c + 1] = (self.P[r][c + 1] + self.P[r + 1][c]
                                        - self.P[r][c] + grid[r][c])

    def sum_region(self, r1: int, c1: int, r2: int, c2: int) -> int:
        P = self.P
        return P[r2 + 1][c2 + 1] - P[r1][c2 + 1] - P[r2 + 1][c1] + P[r1][c1]


def apply_range_updates(n: int, updates: list[tuple[int, int, int]]) -> list[int]:
    """Difference array: add val to [l, r] in O(1) each, then one prefix pass."""
    diff = [0] * (n + 1)
    for l, r, val in updates:
        diff[l] += val                      # start adding at l
        diff[r + 1] -= val                  # stop adding after r
    return list(accumulate(diff))[:n]


if __name__ == "__main__":
    nums = [3, -1, 4, 1, 5]
    p = build_prefix(nums)
    assert p == [0, *accumulate(nums)]
    assert range_sum(p, 1, 3) == 4 and range_sum(p, 0, 4) == 12
    assert subarray_sum_equals_k([1, 1, 1], 2) == 2
    assert subarray_sum_equals_k([1, -1, 0], 0) == 3
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    m = Matrix2DSum([[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5],
                     [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]])
    assert m.sum_region(2, 1, 4, 3) == 8
    assert m.sum_region(1, 1, 2, 2) == 11
    assert apply_range_updates(5, [(1, 3, 2), (2, 4, 3), (0, 2, -2)]) == [-2, 0, 3, 5, 3]
    print("03_prefix_sum.py: all examples passed")

"""
Binary Search

When to use (signals in the problem statement):
    - Sorted array (or rotated sorted), "find target / first / last position"
    - "Minimum X such that condition holds" / "maximum X such that ..." where the
      condition is MONOTONIC in X (false false ... true true) -> search on answer space
    - Required complexity O(log n), or n up to 10^9 for the answer range
Core idea:
    Keep an interval that is guaranteed to contain the answer and halve it each step.
    The cleanest general form: find the FIRST index where predicate(i) is True
    (lower bound). Everything else (exact match, last occurrence, min feasible value)
    can be expressed with that.
Complexity: O(log n) per search; search-on-answer: O(log(range) * cost(check))
Common pitfalls:
    - Infinite loops: with `lo < hi` and `hi = mid`, mid must round DOWN
    - Mixing inclusive [lo, hi] and half-open [lo, hi) conventions in one function
    - Not proving the predicate is monotonic before using search on answer
Practice (NeetCode 150): Binary Search, Search a 2D Matrix, Koko Eating Bananas,
    Find Minimum in Rotated Sorted Array, Search in Rotated Sorted Array,
    Time Based Key-Value Store, Median of Two Sorted Arrays
"""
import bisect
from collections.abc import Callable


# ---------------------------------------------------------------------------
# TEMPLATE 1: classic exact match, inclusive bounds
# ---------------------------------------------------------------------------
def binary_search(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1               # 1. search space [lo, hi] inclusive
    while lo <= hi:                         # 2. non-empty while lo <= hi
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1                    # 3. mid excluded on both sides
        else:
            hi = mid - 1
    return -1


# ---------------------------------------------------------------------------
# TEMPLATE 2: first index where predicate is True (half-open [lo, hi))
# ---------------------------------------------------------------------------
def first_true(lo: int, hi: int, pred: Callable[[int], bool]) -> int:
    """Returns smallest i in [lo, hi) with pred(i) True, or hi if none."""
    while lo < hi:                          # 1. answer is in [lo, hi]
        mid = (lo + hi) // 2                # 2. rounds down -> mid < hi, no infinite loop
        if pred(mid):
            hi = mid                        # 3. mid could be the answer, keep it
        else:
            lo = mid + 1                    # 4. mid is not, discard it
    return lo


def lower_bound(nums: list[int], target: int) -> int:
    """First index with nums[i] >= target  == bisect.bisect_left."""
    return first_true(0, len(nums), lambda i: nums[i] >= target)


def upper_bound(nums: list[int], target: int) -> int:
    """First index with nums[i] > target  == bisect.bisect_right."""
    return first_true(0, len(nums), lambda i: nums[i] > target)


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def search_range(nums: list[int], target: int) -> list[int]:
    """First and last position of target using the two bounds."""
    lo = bisect.bisect_left(nums, target)
    if lo == len(nums) or nums[lo] != target:
        return [-1, -1]
    return [lo, bisect.bisect_right(nums, target) - 1]


def min_eating_speed(piles: list[int], h: int) -> int:
    """Koko: search on answer space. Feasible(speed) is monotonic in speed."""
    def hours_needed(speed: int) -> int:
        return sum((p + speed - 1) // speed for p in piles)   # ceil division
    return first_true(1, max(piles) + 1, lambda s: hours_needed(s) <= h)


def find_min_rotated(nums: list[int]) -> int:
    """Min of rotated sorted array: predicate 'nums[i] <= nums[-1]' is F..F T..T."""
    i = first_true(0, len(nums), lambda i: nums[i] <= nums[-1])
    return nums[i]


def search_rotated(nums: list[int], target: int) -> int:
    """At least one half of [lo, hi] is sorted; decide if target lies in it."""
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:                    # left half sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                        # right half sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


if __name__ == "__main__":
    nums = [1, 3, 5, 7, 9, 11]
    assert binary_search(nums, 7) == 3 and binary_search(nums, 4) == -1
    dup = [1, 2, 2, 2, 3, 5]
    for t in range(0, 7):
        assert lower_bound(dup, t) == bisect.bisect_left(dup, t)
        assert upper_bound(dup, t) == bisect.bisect_right(dup, t)
    assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert find_min_rotated([3, 4, 5, 1, 2]) == 1
    assert find_min_rotated([11, 13, 15, 17]) == 11
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
    # bisect with a key (3.10+): first person aged >= 30 in a list sorted by age
    people = [("a", 20), ("b", 25), ("c", 30), ("d", 35)]
    assert bisect.bisect_left(people, 30, key=lambda p: p[1]) == 2
    print("05_binary_search.py: all examples passed")

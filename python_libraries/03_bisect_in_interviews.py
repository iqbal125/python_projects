"""03 - bisect in interviews: boundaries, counting in a range, sorted inserts, LIS.

bisect_left(a, x)  -> first index i with a[i] >= x   ("lower bound")
bisect_right(a, x) -> first index i with a[i] >  x   ("upper bound")
insort(a, x)       -> insert keeping a sorted: O(log n) search + O(n) shift

Reach for it when: the data is sorted (or you can keep it sorted) and the question is
"where would x go", "how many are < / <= x", "first/last occurrence", "closest value".

Interview tip: say "I'll use bisect for the binary search; happy to hand-write it if you'd
like". Hand-rolled binary search is a classic source of off-by-one bugs.

API tour: ../python_fundamentals/06_heapq_and_bisect.py
"""

import bisect
from collections import defaultdict


# =========================================================================== boundaries

def lower_bound_manual(a: list[int], x: int) -> int:
    lo, hi = 0, len(a)  # search space [lo, hi)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def search_range(a: list[int], x: int) -> tuple[int, int]:
    """First and last index of x in sorted a, or (-1, -1)."""
    left = bisect.bisect_left(a, x)
    if left == len(a) or a[left] != x:
        return (-1, -1)
    return (left, bisect.bisect_right(a, x) - 1)


def count_in_range(a: list[int], lo: int, hi: int) -> int:
    """How many values v in sorted a satisfy lo <= v <= hi. O(log n)."""
    return bisect.bisect_right(a, hi) - bisect.bisect_left(a, lo)


def closest_value(a: list[int], x: int) -> int:
    i = bisect.bisect_left(a, x)
    candidates = a[max(0, i - 1) : i + 1]  # neighbor on each side of the insertion point
    return min(candidates, key=lambda v: (abs(v - x), v))


def demo_boundaries():
    a = [1, 2, 2, 2, 5, 7]
    for x in range(0, 9):
        assert lower_bound_manual(a, x) == bisect.bisect_left(a, x)
    assert search_range(a, 2) == (1, 3) and search_range(a, 3) == (-1, -1)
    assert count_in_range(a, 2, 5) == 4 and count_in_range(a, 8, 9) == 0
    assert closest_value(a, 6) == 5  # tie between 5 and 7 -> smaller
    assert closest_value(a, 100) == 7 and closest_value(a, -5) == 1


# =========================================================================== bucketing / grading

def grade(score: int) -> str:
    # breakpoints: [0,60)->F, [60,70)->D, ... [90,..]->A
    return "FDCBA"[bisect.bisect_right([60, 70, 80, 90], score)]


def demo_grading():
    assert [grade(s) for s in [33, 60, 75, 89, 90, 100]] == ["F", "D", "C", "B", "A", "A"]


# =========================================================================== time-based lookups
# "Value of key at time t" = the latest entry with timestamp <= t.

class TimeMap:
    def __init__(self):
        self.times: defaultdict[str, list[int]] = defaultdict(list)
        self.values: defaultdict[str, list[str]] = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        # timestamps arrive increasing (as in the LeetCode version), so append keeps them sorted
        self.times[key].append(timestamp)
        self.values[key].append(value)

    def get(self, key: str, timestamp: int) -> str:
        i = bisect.bisect_right(self.times[key], timestamp)  # entries with time <= timestamp
        return self.values[key][i - 1] if i else ""


def demo_time_map():
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    tm.set("foo", "bar2", 4)
    assert [tm.get("foo", t) for t in (0, 1, 3, 4, 5)] == ["", "bar", "bar", "bar2", "bar2"]


# =========================================================================== sorted inserts

def running_rank(stream: list[int]) -> list[int]:
    """For each value, how many earlier values are strictly smaller."""
    seen: list[int] = []
    out = []
    for x in stream:
        out.append(bisect.bisect_left(seen, x))
        bisect.insort(seen, x)  # O(n) shift: fine for interviews; mention SortedList for big n
    return out


def demo_sorted_inserts():
    stream = [5, 2, 6, 1, 5]
    brute = [sum(y < x for y in stream[:i]) for i, x in enumerate(stream)]
    assert running_rank(stream) == brute == [0, 0, 2, 0, 2]


# =========================================================================== LIS in O(n log n)

def lis_length_dp(nums: list[int]) -> int:
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp, default=0)


def lis_length(nums: list[int]) -> int:
    # tails[k] = smallest possible tail of an increasing subsequence of length k+1
    tails: list[int] = []
    for x in nums:
        i = bisect.bisect_left(tails, x)  # bisect_right would allow equal values (non-decreasing)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


def demo_lis():
    for nums in ([10, 9, 2, 5, 3, 7, 101, 18], [0, 1, 0, 3, 2, 3], [7, 7, 7], []):
        assert lis_length(nums) == lis_length_dp(nums)


# =========================================================================== bisect with key= (3.10+)
# Search a list of records sorted by a field, without building a separate list of keys.

def first_event_at_or_after(events: list[tuple[int, str]], t: int) -> str | None:
    i = bisect.bisect_left(events, t, key=lambda e: e[0])  # x is compared to key(item)
    return events[i][1] if i < len(events) else None


def demo_key():
    events = [(1, "boot"), (5, "login"), (9, "logout")]
    assert first_event_at_or_after(events, 4) == "login"
    assert first_event_at_or_after(events, 10) is None


# =========================================================================== binary search on the answer
# bisect also works on a virtual sequence: anything with __getitem__ and __len__.

def min_eating_speed(piles: list[int], hours: int) -> int:
    """Koko Eating Bananas: smallest speed k that finishes within `hours`."""

    class Finishes:  # Finishes()[k] is True if speed k+1 is fast enough (monotonic False..True)
        def __len__(self):
            return max(piles)

        def __getitem__(self, i: int) -> bool:
            k = i + 1
            return sum((p + k - 1) // k for p in piles) <= hours

    return bisect.bisect_left(Finishes(), True) + 1


def demo_search_answer():
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    # Simpler alternative on 3.10+: bisect_left(range(1, max(piles) + 1), True, key=finishes)


if __name__ == "__main__":
    demo_boundaries()
    demo_grading()
    demo_time_map()
    demo_sorted_inserts()
    demo_lis()
    demo_key()
    demo_search_answer()
    print("03_bisect_in_interviews: all checks passed")

"""05 - functools in interviews: @cache for DP, cmp_to_key, reduce, partial, total_ordering.

@cache / @lru_cache(maxsize=None) turn a recursive brute force into top-down DP:
each distinct argument tuple is computed once. Complexity = (# distinct states) x (work per state).

Interview flow that works well:
    1. write the recursive brute force
    2. add @cache -> top-down DP, state the new complexity
    3. if asked, convert to bottom-up / space-optimized

API tour: ../python_fundamentals/07_itertools_and_functools.py
"""

import operator
import sys
from dataclasses import dataclass
from functools import cache, cmp_to_key, lru_cache, partial, reduce, total_ordering


# =========================================================================== @cache = memoized DP

calls = {"plain": 0, "cached": 0}


def climb_plain(n: int) -> int:
    calls["plain"] += 1
    return 1 if n <= 1 else climb_plain(n - 1) + climb_plain(n - 2)  # O(2^n)


@cache
def climb_cached(n: int) -> int:
    calls["cached"] += 1
    return 1 if n <= 1 else climb_cached(n - 1) + climb_cached(n - 2)  # O(n)


def demo_cache_speedup():
    assert climb_plain(20) == climb_cached(20) == 10946
    assert calls["plain"] == 21891 and calls["cached"] == 21  # each n computed once
    climb_cached.cache_clear()  # reset between test cases if the function is module-level


def word_break(s: str, words: list[str]) -> bool:
    word_set = set(words)

    @cache  # define INSIDE so the cache doesn't leak between calls with different inputs
    def can_break(i: int) -> bool:
        if i == len(s):
            return True
        return any(s[i:j] in word_set and can_break(j) for j in range(i + 1, len(s) + 1))

    return can_break(0)


def edit_distance(a: str, b: str) -> int:
    @cache
    def solve(i: int, j: int) -> int:  # min edits to turn a[i:] into b[j:]
        if i == len(a):
            return len(b) - j
        if j == len(b):
            return len(a) - i
        if a[i] == b[j]:
            return solve(i + 1, j + 1)
        return 1 + min(solve(i + 1, j), solve(i, j + 1), solve(i + 1, j + 1))  # del, ins, replace

    return solve(0, 0)


def coin_change(coins: list[int], amount: int) -> int:
    @lru_cache(maxsize=None)  # same as @cache; lru_cache(maxsize=N) bounds memory
    def fewest(rem: int) -> float:
        if rem == 0:
            return 0
        if rem < 0:
            return float("inf")
        return 1 + min(fewest(rem - c) for c in coins)

    best = fewest(amount)
    return -1 if best == float("inf") else int(best)


def demo_dp():
    assert word_break("leetcode", ["leet", "code"]) and not word_break("catsandog", ["cats", "dog", "sand", "and", "cat"])
    assert edit_distance("horse", "ros") == 3 and edit_distance("", "abc") == 3
    assert coin_change([1, 2, 5], 11) == 3 and coin_change([2], 3) == -1
    # Gotchas:
    #  - arguments must be hashable: pass tuples, not lists
    #  - deep recursion: default limit is ~1000 frames. For n ~ 10^4 either raise it
    #    (sys.setrecursionlimit) or switch to bottom-up iteration.
    assert sys.getrecursionlimit() >= 1000


# =========================================================================== cmp_to_key
# For orderings that aren't "sort by a key", e.g. comparing two items against each other.

def largest_number(nums: list[int]) -> str:
    def compare(a: str, b: str) -> int:
        # a before b if a+b is the bigger concatenation
        return -1 if a + b > b + a else (1 if a + b < b + a else 0)

    ordered = sorted(map(str, nums), key=cmp_to_key(compare))
    result = "".join(ordered)
    return "0" if result[0] == "0" else result


def demo_cmp_to_key():
    assert largest_number([3, 30, 34, 5, 9]) == "9534330"
    assert largest_number([0, 0]) == "0"
    # Most of the time a key is enough and faster: sort by (-score, name)
    people = [("bo", 90), ("al", 90), ("cy", 95)]
    assert sorted(people, key=lambda p: (-p[1], p[0])) == [("cy", 95), ("al", 90), ("bo", 90)]


# =========================================================================== reduce / partial

def demo_reduce_partial():
    # reduce folds a sequence into one value. Prefer sum/max/any/math.prod when they exist.
    assert reduce(operator.xor, [4, 1, 2, 1, 2]) == 4  # Single Number: pairs cancel out
    assert reduce(lambda acc, d: acc * 10 + d, [1, 2, 3], 0) == 123  # digits -> int

    # partial pre-fills arguments: handy for keys/callbacks
    to_int_base2 = partial(int, base=2)
    assert to_int_base2("1011") == 11
    assert sorted(["10", "1", "11"], key=to_int_base2) == ["1", "10", "11"]


# =========================================================================== total_ordering
# Define __eq__ and ONE of __lt__/__le__/__gt__/__ge__; get the rest for free.
# Useful for objects in a heap or sort. (A dataclass(order=True) is often simpler.)

@total_ordering
@dataclass
class Version:
    raw: str

    def _parts(self) -> tuple[int, ...]:
        return tuple(int(p) for p in self.raw.split("."))

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Version) and self._parts() == other._parts()

    def __lt__(self, other: "Version") -> bool:
        return self._parts() < other._parts()


def demo_total_ordering():
    assert Version("1.10") > Version("1.9")  # string comparison would get this wrong
    assert max(map(Version, ["1.2", "1.10", "1.9"])) == Version("1.10")


if __name__ == "__main__":
    demo_cache_speedup()
    demo_dp()
    demo_cmp_to_key()
    demo_reduce_partial()
    demo_total_ordering()
    print("05_functools_in_interviews: all checks passed")

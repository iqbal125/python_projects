"""07 - itertools (lazy iterator building blocks) and functools (higher-order helpers)."""

import functools
import itertools
import operator
import sys
from functools import cache, cmp_to_key, lru_cache, partial, reduce, total_ordering, wraps


def demo_combinatorics():
    assert list(itertools.product([0, 1], repeat=2)) == [(0, 0), (0, 1), (1, 0), (1, 1)]
    assert list(itertools.product("ab", "xy")) == [("a", "x"), ("a", "y"), ("b", "x"), ("b", "y")]
    assert len(list(itertools.permutations("abc"))) == 6  # n!
    assert list(itertools.permutations("abc", 2))[:2] == [("a", "b"), ("a", "c")]
    assert list(itertools.combinations("abc", 2)) == [("a", "b"), ("a", "c"), ("b", "c")]
    assert list(itertools.combinations_with_replacement("ab", 2)) == [("a", "a"), ("a", "b"), ("b", "b")]
    # all subsets (power set)
    s = [1, 2, 3]
    power = [c for r in range(len(s) + 1) for c in itertools.combinations(s, r)]
    assert len(power) == 8 and () in power and (1, 2, 3) in power


def demo_accumulate():
    nums = [1, 2, 3, 4]
    assert list(itertools.accumulate(nums)) == [1, 3, 6, 10]  # prefix sums
    assert list(itertools.accumulate(nums, initial=0)) == [0, 1, 3, 6, 10]  # handy for range sums
    assert list(itertools.accumulate([3, 1, 5, 2], max)) == [3, 3, 5, 5]  # running max
    assert list(itertools.accumulate(nums, operator.mul)) == [1, 2, 6, 24]
    pre = list(itertools.accumulate(nums, initial=0))
    assert pre[3] - pre[1] == 2 + 3  # sum(nums[1:3])


def demo_groupby():
    # groupby groups CONSECUTIVE equal keys -> sort first for global grouping
    data = "aaabccaa"
    assert [(k, len(list(g))) for k, g in itertools.groupby(data)] == [
        ("a", 3), ("b", 1), ("c", 2), ("a", 2)]  # run-length encoding
    words = ["bob", "amy", "al", "bea"]
    by_letter = {k: list(g) for k, g in itertools.groupby(sorted(words), key=lambda w: w[0])}
    assert by_letter == {"a": ["al", "amy"], "b": ["bea", "bob"]}


def demo_iterator_tools():
    assert list(itertools.chain([1, 2], (3,), "ab")) == [1, 2, 3, "a", "b"]
    assert list(itertools.chain.from_iterable([[1], [2, 3]])) == [1, 2, 3]  # flatten 1 level
    assert list(itertools.islice(range(100), 2, 10, 3)) == [2, 5, 8]  # slice any iterator
    assert list(itertools.islice(itertools.count(10, 5), 3)) == [10, 15, 20]  # infinite counter
    assert list(itertools.islice(itertools.cycle("ab"), 5)) == ["a", "b", "a", "b", "a"]
    assert list(itertools.repeat(0, 3)) == [0, 0, 0]
    assert list(itertools.pairwise([1, 3, 6])) == [(1, 3), (3, 6)]  # 3.10+
    assert [b - a for a, b in itertools.pairwise([1, 3, 6])] == [2, 3]  # diffs
    assert list(itertools.zip_longest("ab", [1], fillvalue="-")) == [("a", 1), ("b", "-")]
    assert list(itertools.takewhile(lambda x: x < 3, [1, 2, 5, 1])) == [1, 2]
    assert list(itertools.dropwhile(lambda x: x < 3, [1, 2, 5, 1])) == [5, 1]
    assert list(itertools.compress("abc", [1, 0, 1])) == ["a", "c"]
    assert list(itertools.starmap(pow, [(2, 3), (3, 2)])) == [8, 9]
    if sys.version_info >= (3, 12):
        assert list(itertools.batched("abcde", 2)) == [("a", "b"), ("c", "d"), ("e",)]  # 3.12+


def demo_cache():
    calls = 0

    @cache  # unbounded memo (3.9+); same as lru_cache(maxsize=None)
    def fib(n: int) -> int:
        nonlocal calls
        calls += 1
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    assert fib(80) == 23416728348467685 and calls == 81  # each n computed once
    fib.cache_clear()  # reset between test cases (important in LeetCode-style classes)
    assert fib.cache_info().currsize == 0

    @lru_cache(maxsize=2)  # bounded: evicts least-recently used
    def sq(x: int) -> int:
        return x * x

    sq(1), sq(2), sq(3)
    assert sq.cache_info().currsize == 2
    # Args must be hashable (pass tuples, not lists).
    # Deep recursion: memoized DFS can exceed the default limit (~1000):
    #   sys.setrecursionlimit(10**6) -- or convert to bottom-up / iterative.
    assert sys.getrecursionlimit() >= 1000


def demo_reduce_partial():
    assert reduce(operator.add, [1, 2, 3, 4]) == 10
    assert reduce(lambda acc, x: acc * 10 + x, [1, 2, 3], 0) == 123  # with initializer
    assert reduce(operator.xor, [4, 1, 2, 1, 2]) == 4  # single number
    base2 = partial(int, base=2)  # pre-fill args
    assert base2("101") == 5
    pow_of_2 = partial(pow, 2)
    assert pow_of_2(5) == 32


def demo_cmp_to_key():
    # custom pairwise comparison -> key; e.g. "largest number" from ints
    def cmp(a: str, b: str) -> int:
        return -1 if a + b > b + a else (1 if a + b < b + a else 0)

    nums = [3, 30, 34, 5, 9]
    assert "".join(sorted(map(str, nums), key=cmp_to_key(cmp))) == "9534330"


@total_ordering  # define __eq__ and one of __lt__/__le__/... ; the rest are derived
class Version:
    def __init__(self, major: int, minor: int):
        self.t = (major, minor)

    def __eq__(self, other):
        return self.t == other.t

    def __lt__(self, other):
        return self.t < other.t


def demo_total_ordering_and_wraps():
    assert Version(1, 2) <= Version(1, 3) and Version(2, 0) >= Version(1, 9)
    assert max([Version(1, 0), Version(3, 1)]).t == (3, 1)

    def logged(fn):
        @wraps(fn)  # copies __name__, __doc__, __wrapped__ etc.
        def wrapper(*a, **kw):
            return fn(*a, **kw)
        return wrapper

    @logged
    def add(a, b):
        """Add two numbers."""
        return a + b

    assert add.__name__ == "add" and add.__doc__ == "Add two numbers." and add(1, 2) == 3
    assert functools.reduce is reduce


if __name__ == "__main__":
    demo_combinatorics()
    demo_accumulate()
    demo_groupby()
    demo_iterator_tools()
    demo_cache()
    demo_reduce_partial()
    demo_cmp_to_key()
    demo_total_ordering_and_wraps()
    print("07_itertools_and_functools: all checks passed")

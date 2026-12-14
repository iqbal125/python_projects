"""04 - itertools in interviews: replace nested loops and index bookkeeping.

| Need                                   | Tool                               |
| -------------------------------------- | ---------------------------------- |
| every pair / triple (order irrelevant) | combinations(xs, r)                |
| every ordering                         | permutations(xs, r)                |
| cartesian product / nested loops       | product(a, b) or product(xs, repeat=n) |
| runs of equal consecutive items        | groupby(xs)                        |
| prefix sums / running max              | accumulate(xs[, func], initial=0)  |
| consecutive pairs (a[i], a[i+1])       | pairwise(xs)                       |
| first n of a generator                 | islice(gen, n)                     |
| flatten one level                      | chain.from_iterable(xss)           |
| zip uneven lists                       | zip_longest(a, b, fillvalue=...)   |

Interview reality: combinations/permutations are great for brute-force baselines and for
small inputs (n <= ~10). Say the complexity out loud: C(n, r), n!, len(a) * len(b).

API tour: ../python_fundamentals/07_itertools_and_functools.py
"""

import operator
from itertools import (
    accumulate,
    chain,
    combinations,
    groupby,
    islice,
    pairwise,
    permutations,
    product,
    zip_longest,
)


# =========================================================================== combinations / product

def two_sum_pairs_loops(nums: list[int], target: int) -> list[tuple[int, int]]:
    out = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                out.append((i, j))
    return out


def two_sum_pairs(nums: list[int], target: int) -> list[tuple[int, int]]:
    # Same O(n^2) brute force, no index bookkeeping. Use as a baseline to test a fast solution.
    return [(i, j) for (i, a), (j, b) in combinations(enumerate(nums), 2) if a + b == target]


def letter_combinations(digits: str) -> list[str]:
    phone = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
             "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
    if not digits:
        return []
    return ["".join(p) for p in product(*(phone[d] for d in digits))]


def neighbors8(r: int, c: int, rows: int, cols: int) -> list[tuple[int, int]]:
    # product replaces two nested loops over the offsets -1, 0, 1
    return [
        (r + dr, c + dc)
        for dr, dc in product((-1, 0, 1), repeat=2)
        if (dr, dc) != (0, 0) and 0 <= r + dr < rows and 0 <= c + dc < cols
    ]


def unique_permutations(s: str) -> list[str]:
    return sorted({"".join(p) for p in permutations(s)})  # set removes duplicate orderings


def demo_combinatorics():
    nums = [1, 2, 3, 2, 4]
    assert two_sum_pairs(nums, 5) == two_sum_pairs_loops(nums, 5) == [(0, 4), (1, 2), (2, 3)]
    assert letter_combinations("23") == ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    assert len(neighbors8(0, 0, 3, 3)) == 3 and len(neighbors8(1, 1, 3, 3)) == 8
    assert unique_permutations("aab") == ["aab", "aba", "baa"]


# =========================================================================== groupby
# Groups CONSECUTIVE equal keys. To group all equal items, sort by the same key first
# (or just use a defaultdict, which is O(n) instead of O(n log n)).

def compress_manual(s: str) -> str:
    if not s:
        return ""
    out, run_char, run_len = [], s[0], 1
    for ch in s[1:]:
        if ch == run_char:
            run_len += 1
        else:
            out.append(f"{run_char}{run_len}")
            run_char, run_len = ch, 1
    out.append(f"{run_char}{run_len}")
    return "".join(out)


def compress(s: str) -> str:
    return "".join(f"{ch}{len(list(run))}" for ch, run in groupby(s))


def longest_run(nums: list[int]) -> int:
    return max((len(list(g)) for _, g in groupby(nums)), default=0)


def demo_groupby():
    for s in ["aaabccdddd", "a", "", "abc"]:
        assert compress(s) == compress_manual(s)
    assert compress("aaabccdddd") == "a3b1c2d4"
    assert longest_run([1, 1, 0, 1, 1, 1, 0]) == 3
    # Gotcha: groupby without sorting
    assert [k for k, _ in groupby("abab")] == ["a", "b", "a", "b"]
    assert [k for k, _ in groupby(sorted("abab"))] == ["a", "b"]


# =========================================================================== accumulate (prefix sums)

def range_sum_queries(nums: list[int], queries: list[tuple[int, int]]) -> list[int]:
    prefix = list(accumulate(nums, initial=0))  # prefix[i] = sum(nums[:i]); len n + 1
    return [prefix[r + 1] - prefix[l] for l, r in queries]  # inclusive [l, r] in O(1)


def max_profit(prices: list[int]) -> int:
    """Best time to buy and sell once: sell price minus the cheapest price so far."""
    cheapest = accumulate(prices, min)  # running minimum
    return max((p - lo for p, lo in zip(prices, cheapest)), default=0)


def demo_accumulate():
    nums = [-2, 0, 3, -5, 2, -1]
    queries = [(0, 2), (2, 5), (0, 5)]
    assert range_sum_queries(nums, queries) == [sum(nums[l : r + 1]) for l, r in queries]
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5 and max_profit([7, 6, 4]) == 0
    assert list(accumulate([1, 2, 3, 4], operator.mul)) == [1, 2, 6, 24]  # running product


# =========================================================================== pairwise / islice / chain / zip_longest

def is_strictly_increasing(nums: list[int]) -> bool:
    return all(a < b for a, b in pairwise(nums))  # vs. range(len(nums) - 1) index juggling


def fib():
    a, b = 0, 1
    while True:  # infinite generator
        yield a
        a, b = b, a + b


def flatten(nested: list[list[int]]) -> list[int]:
    return list(chain.from_iterable(nested))


def add_binary_strings(a: str, b: str) -> str:
    """Add two binary strings digit by digit, right to left."""
    out, carry = [], 0
    for x, y in zip_longest(reversed(a), reversed(b), fillvalue="0"):
        carry, bit = divmod(int(x) + int(y) + carry, 2)
        out.append(str(bit))
    if carry:
        out.append("1")
    return "".join(reversed(out))


def demo_iterator_helpers():
    assert is_strictly_increasing([1, 2, 5]) and not is_strictly_increasing([1, 2, 2])
    assert list(islice(fib(), 10)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]  # can't slice a generator
    assert flatten([[1, 2], [], [3]]) == [1, 2, 3]
    for a, b in [("11", "1"), ("1010", "1011"), ("0", "0")]:
        assert add_binary_strings(a, b) == bin(int(a, 2) + int(b, 2))[2:]


if __name__ == "__main__":
    demo_combinatorics()
    demo_groupby()
    demo_accumulate()
    demo_iterator_helpers()
    print("04_itertools_in_interviews: all checks passed")

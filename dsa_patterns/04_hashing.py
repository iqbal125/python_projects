"""
Hashing (dict / set / Counter)

When to use (signals in the problem statement):
    - "Have we seen this before?", "contains duplicate", "first unique"
    - "Pair that sums to target" in an UNSORTED array (complement lookup)
    - "Group items that are equivalent" (anagrams, same pattern)
    - Frequency questions: "most common", "appears more than n/2", "top k"
    - Need O(1) membership tests to replace an inner loop
Core idea:
    Trade memory for time: a hash table gives O(1) average insert/lookup, turning
    O(n^2) "search for a partner" loops into O(n) single passes. The key design
    question is: WHAT do I use as the key? (value, complement, canonical signature)
Complexity: O(n) time, O(n) space (average case)
Common pitfalls:
    - Lists/dicts/sets are unhashable -> convert keys to tuple / frozenset / str
    - In complement lookup, check BEFORE inserting so an element doesn't pair with itself
    - Counter subtraction drops non-positive counts (c1 - c2); use .subtract() to keep them
Practice (NeetCode 150): Contains Duplicate, Valid Anagram, Two Sum, Group Anagrams,
    Top K Frequent Elements, Longest Consecutive Sequence, Valid Sudoku
"""
from collections import Counter, defaultdict


# ---------------------------------------------------------------------------
# TEMPLATE: one pass with a lookup table
# ---------------------------------------------------------------------------
def hashing_template(items: list[int]) -> dict[int, int]:
    table: dict[int, int] = {}               # 1. choose key -> value (count, index, list...)
    for i, x in enumerate(items):
        key = x                              # 2. compute the key (maybe a signature)
        if key in table:                     # 3. query BEFORE updating if pairing with past
            pass                             #    ...react to a hit...
        table[key] = table.get(key, 0) + 1   # 4. update the table
    return table


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def contains_duplicate(nums: list[int]) -> bool:
    """Seen-set: early exit on first repeat."""
    seen: set[int] = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False                             # one-liner: len(set(nums)) != len(nums)


def two_sum(nums: list[int], target: int) -> list[int]:
    """Complement lookup: value -> index of values seen so far."""
    index_of: dict[int, int] = {}
    for i, x in enumerate(nums):
        if target - x in index_of:           # check first so x can't pair with itself
            return [index_of[target - x], i]
        index_of[x] = i
    return []


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Group by canonical key. sorted() key is O(k log k); a 26-count tuple is O(k)."""
    groups: defaultdict[tuple[int, ...], list[str]] = defaultdict(list)
    for w in words:
        counts = [0] * 26
        for ch in w:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(w)      # tuple is hashable, list is not
    return list(groups.values())


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """Frequency counting + bucket sort by count: O(n)."""
    freq = Counter(nums)
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for value, count in freq.items():
        buckets[count].append(value)         # index = frequency
    result: list[int] = []
    for count in range(len(buckets) - 1, 0, -1):
        for value in buckets[count]:
            result.append(value)
            if len(result) == k:
                return result
    return result                            # or: [v for v, _ in freq.most_common(k)]


def longest_consecutive(nums: list[int]) -> int:
    """Set membership: only start counting at sequence starts (x-1 not in set)."""
    s = set(nums)
    best = 0
    for x in s:
        if x - 1 not in s:                   # x is the start of a run -> O(n) total
            length = 1
            while x + length in s:
                length += 1
            best = max(best, length)
    return best


if __name__ == "__main__":
    assert hashing_template([1, 2, 1]) == {1: 2, 2: 1}
    assert contains_duplicate([1, 2, 3, 1]) and not contains_duplicate([1, 2, 3])
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 3], 6) == [0, 1]
    groups = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(sorted(g) for g in groups) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([]) == 0
    print("04_hashing.py: all examples passed")

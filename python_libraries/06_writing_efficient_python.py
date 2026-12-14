"""06 - Writing efficient Python: slow pattern vs fast pattern, measured.

Each pair computes the same result (asserted) and is timed with timeit, so you can see
the difference on your own machine instead of taking it on faith. Runs in a few seconds.

The big wins are ALGORITHMIC (wrong data structure = wrong Big-O): expect 10x-500x.
The micro wins (comprehension vs loop, max(key=) vs manual) are often only 1.1x-5x;
they matter more for readability and showing fluency than for speed.

Run: python 06_writing_efficient_python.py
"""

import random
import timeit
from collections import Counter, deque

RESULTS: list[tuple[str, float, float]] = []


def compare(label: str, slow, fast, number: int = 5) -> None:
    """Assert slow() == fast(), then time both."""
    assert slow() == fast(), f"{label}: results differ"
    t_slow = timeit.timeit(slow, number=number)
    t_fast = timeit.timeit(fast, number=number)
    RESULTS.append((label, t_slow, t_fast))


# --------------------------------------------------------------------------- 1. data structure choice (Big-O)
N = 20_000
DATA = list(range(N))
LOOKUPS = list(range(0, 2 * N, 7))


def membership_in_list():
    return sum(1 for x in LOOKUPS if x in DATA)  # O(n) per lookup -> O(n*m)


def membership_in_set():
    s = set(DATA)  # O(n) once, then O(1) per lookup
    return sum(1 for x in LOOKUPS if x in s)


def queue_with_list():
    q, out = list(range(N)), 0
    while q:
        out += q.pop(0)  # O(n): shifts every remaining element
    return out


def queue_with_deque():
    q, out = deque(range(N)), 0
    while q:
        out += q.popleft()  # O(1)
    return out


def count_with_list_count():
    words = [str(i % 200) for i in range(5_000)]
    return {w: words.count(w) for w in words}  # .count is O(n) each -> O(n^2)


def count_with_counter():
    words = [str(i % 200) for i in range(5_000)]
    return dict(Counter(words))  # one pass


# --------------------------------------------------------------------------- 2. strings
PARTS = [str(i) for i in range(50_000)]


def concat_with_plus():
    s = ""
    for p in PARTS:
        s += p  # may copy the string each time (CPython sometimes optimizes, don't rely on it)
    return s


def concat_with_join():
    return "".join(PARTS)  # one allocation


# --------------------------------------------------------------------------- 3. loops vs comprehensions / built-ins
NUMS = list(range(200_000))


def squares_loop():
    out = []
    for x in NUMS:
        if x % 2 == 0:
            out.append(x * x)
    return out


def squares_comprehension():
    return [x * x for x in NUMS if x % 2 == 0]


def sum_loop():
    total = 0
    for x in NUMS:
        total += x
    return total


def sum_builtin():
    return sum(NUMS)  # loop runs in C


def max_by_loop():
    best = NUMS[0]
    for x in NUMS:
        if (x * 7919) % 10007 > (best * 7919) % 10007:
            best = x
    return best


def max_by_key():
    return max(NUMS, key=lambda x: (x * 7919) % 10007)


# --------------------------------------------------------------------------- 4. fewer passes / early exit

def has_negative_full_pass():
    return len([x for x in NUMS if x < 0 or x == 10]) > 0  # builds a whole list


def has_negative_any():
    return any(x < 0 or x == 10 for x in NUMS)  # stops at the first match


SHUFFLED = NUMS[:]
random.Random(0).shuffle(SHUFFLED)  # on already-sorted input Timsort is O(n) and "wins" — a
                                    # benchmark trap; always time realistic (unsorted) data


def min_and_max_sort():
    s = sorted(SHUFFLED)  # O(n log n) to get two values
    return s[0], s[-1]


def min_and_max_builtin():
    return min(SHUFFLED), max(SHUFFLED)  # two O(n) passes


# --------------------------------------------------------------------------- 5. repeated work inside loops
WORDS = ["apple", "Banana", "cherry", "Date"] * 10_000
STOP = ["the", "a", "an", "of", "and", "date"]


def filter_recomputing():
    return [w for w in WORDS if w.lower() not in [s.lower() for s in STOP]]  # rebuilds list per word


def filter_precomputed():
    stop = {s.lower() for s in STOP}  # hoist invariant work out of the loop
    return [w for w in WORDS if w.lower() not in stop]


# --------------------------------------------------------------------------- 6. sorting

RECORDS = [(f"user{i % 997}", i % 101) for i in range(50_000)]


def top_10_sort_all():
    return sorted(RECORDS, key=lambda r: (-r[1], r[0]))[:10]


def top_10_heapq():
    import heapq

    return heapq.nsmallest(10, RECORDS, key=lambda r: (-r[1], r[0]))  # O(n log k)


if __name__ == "__main__":
    compare("x in list  vs  x in set", membership_in_list, membership_in_set, number=1)
    compare("list.pop(0)  vs  deque.popleft()", queue_with_list, queue_with_deque, number=1)
    compare("list.count in loop  vs  Counter", count_with_list_count, count_with_counter, number=1)
    compare("str +=  vs  ''.join", concat_with_plus, concat_with_join)
    compare("for+append  vs  comprehension", squares_loop, squares_comprehension)
    compare("manual sum  vs  sum()", sum_loop, sum_builtin)
    compare("manual argmax  vs  max(key=)", max_by_loop, max_by_key)
    compare("build list  vs  any() early exit", has_negative_full_pass, has_negative_any)
    compare("sorted()[0],[-1]  vs  min(), max()", min_and_max_sort, min_and_max_builtin)
    compare("recompute in loop  vs  hoisted set", filter_recomputing, filter_precomputed, number=1)
    compare("sort all  vs  heapq.nsmallest(10)", top_10_sort_all, top_10_heapq)

    width = max(len(label) for label, *_ in RESULTS)
    print(f"{'pattern':<{width}}   slow (s)   fast (s)   speedup")
    for label, slow, fast in RESULTS:
        print(f"{label:<{width}}   {slow:8.4f}   {fast:8.4f}   {slow / fast:6.1f}x")
    print("\n06_writing_efficient_python: all results matched")

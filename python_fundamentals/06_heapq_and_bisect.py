"""06 - heapq (binary min-heap on a list) and bisect (binary search on sorted lists)."""

import bisect
import heapq
import itertools
from dataclasses import dataclass


def demo_heap_basics():
    h = [5, 1, 8, 3]
    heapq.heapify(h)  # O(n), in place; h[0] is always the min
    assert h[0] == 1
    heapq.heappush(h, 0)  # O(log n)
    assert heapq.heappop(h) == 0  # O(log n)
    assert heapq.heappop(h) == 1
    # heappushpop: push then pop (efficient; returns smaller of new item & min)
    assert heapq.heappushpop(h, 2) == 2  # 2 < min(3) -> 2 comes right back
    # heapreplace: pop then push (always pops the old min, even if new is smaller)
    assert heapq.heapreplace(h, 100) == 3
    assert sorted(h) == [5, 8, 100]
    # heap sort
    data = [4, 2, 9, 1]
    heapq.heapify(data)
    assert [heapq.heappop(data) for _ in range(len(data))] == [1, 2, 4, 9]


def demo_nlargest_nsmallest():
    nums = [5, 1, 9, 3, 7]
    assert heapq.nlargest(2, nums) == [9, 7] and heapq.nsmallest(2, nums) == [1, 3]
    words = ["aaa", "b", "cc"]
    assert heapq.nlargest(1, words, key=len) == ["aaa"]
    # k largest via a size-k MIN-heap: O(n log k), memory O(k)
    k, heap = 3, []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)  # drop the smallest
    assert heap[0] == 5  # kth largest sits at the root
    # lazy k-way merge of already-sorted inputs
    assert list(heapq.merge([1, 4], [2, 3])) == [1, 2, 3, 4]


def demo_max_heap():
    # heapq is min-only: negate keys to get a max-heap
    nums = [3, 1, 4, 1, 5]
    h = [-x for x in nums]
    heapq.heapify(h)
    assert -h[0] == 5 and -heapq.heappop(h) == 5
    # 3.14 adds heapq.heapify_max / heappush_max / heappop_max; negation works everywhere.
    if hasattr(heapq, "heappush_max"):
        mh = []
        for x in nums:
            heapq.heappush_max(mh, x)
        assert heapq.heappop_max(mh) == 5


@dataclass
class Task:
    name: str  # NOT orderable -> comparing two Tasks raises TypeError


def demo_tuples_and_tiebreakers():
    # heap of (priority, item): ties fall through to comparing the item
    h = [(2, "b"), (1, "z"), (1, "a")]
    heapq.heapify(h)
    assert heapq.heappop(h) == (1, "a")
    # If items aren't comparable, equal priorities crash. Add a unique counter.
    counter = itertools.count()
    pq: list[tuple[int, int, Task]] = []
    for prio, name in [(1, "x"), (1, "y"), (0, "z")]:
        heapq.heappush(pq, (prio, next(counter), Task(name)))
    order = [heapq.heappop(pq)[2].name for _ in range(3)]
    assert order == ["z", "x", "y"]  # counter also gives FIFO among equal priorities
    try:
        heapq.heapify([(1, Task("a")), (1, Task("b"))])
        raise AssertionError
    except TypeError:
        pass
    # Dijkstra-style "lazy deletion": push duplicates, skip stale entries on pop
    dist = {"a": 0}
    pq2 = [(5, "b"), (2, "b")]
    heapq.heapify(pq2)
    seen = set()
    while pq2:
        d, node = heapq.heappop(pq2)
        if node in seen:
            continue  # stale entry
        seen.add(node)
        dist[node] = d
    assert dist["b"] == 2


def demo_bisect():
    a = [1, 2, 4, 4, 4, 7]
    # bisect_left: first index where x could go (first i with a[i] >= x)
    # bisect_right: index after the last x (first i with a[i] > x)
    assert bisect.bisect_left(a, 4) == 2 and bisect.bisect_right(a, 4) == 5
    assert bisect.bisect(a, 4) == 5  # bisect == bisect_right
    # count of x in sorted list / range count
    assert bisect.bisect_right(a, 4) - bisect.bisect_left(a, 4) == 3
    assert bisect.bisect_right(a, 5) - bisect.bisect_left(a, 2) == 4  # values in [2, 5]
    # membership test in sorted list
    i = bisect.bisect_left(a, 7)
    assert i < len(a) and a[i] == 7
    # insort keeps list sorted (O(log n) search + O(n) insert)
    b = [1, 3]
    bisect.insort(b, 2)
    assert b == [1, 2, 3]
    # lo/hi bounds restrict the search window
    assert bisect.bisect_left(a, 4, lo=3) == 3


def demo_bisect_key():
    # key= (3.10+): the list must be sorted BY THAT KEY; x is compared as a key value
    people = [("amy", 20), ("bob", 30), ("cat", 40)]
    idx = bisect.bisect_left(people, 30, key=lambda p: p[1])
    assert people[idx] == ("bob", 30)
    bisect.insort(people, ("dan", 35), key=lambda p: p[1])  # insort takes the full item
    assert [p[0] for p in people] == ["amy", "bob", "dan", "cat"]
    # binary search on an answer space with key= over a range
    # smallest x in [0, 100) with x*x >= 50
    assert bisect.bisect_left(range(100), True, key=lambda x: x * x >= 50) == 8


if __name__ == "__main__":
    demo_heap_basics()
    demo_nlargest_nsmallest()
    demo_max_heap()
    demo_tuples_and_tiebreakers()
    demo_bisect()
    demo_bisect_key()
    print("06_heapq_and_bisect: all checks passed")

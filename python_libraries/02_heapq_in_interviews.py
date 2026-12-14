"""02 - heapq in interviews: top-k, k-way merge, scheduling, running median, Dijkstra.

heapq is a MIN-heap on a plain list. Push/pop O(log n), peek heap[0] O(1), heapify O(n).

Reach for it when the problem says: "k largest / smallest / closest", "merge k sorted",
"next event / earliest deadline", "median of a stream", "cheapest / shortest path".

API tour: ../python_fundamentals/06_heapq_and_bisect.py
"""

import heapq
from collections import defaultdict
from itertools import count


# =========================================================================== top-k
# Sorting is O(n log n). A size-k heap is O(n log k): better when k << n, and it
# works on a stream you can't hold in memory.

def k_largest_sort(nums: list[int], k: int) -> list[int]:
    return sorted(nums, reverse=True)[:k]


def k_largest_heap(nums: list[int], k: int) -> list[int]:
    heap: list[int] = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)  # drop the smallest; heap keeps the k largest seen so far
    return sorted(heap, reverse=True)


def kth_largest(nums: list[int], k: int) -> int:
    return heapq.nlargest(k, nums)[-1]  # one-liner; nlargest is O(n log k)


def k_closest_points(points: list[tuple[int, int]], k: int) -> list[tuple[int, int]]:
    return heapq.nsmallest(k, points, key=lambda p: p[0] ** 2 + p[1] ** 2)  # key= works here


def demo_top_k():
    nums = [3, 2, 1, 5, 6, 4]
    assert k_largest_heap(nums, 2) == k_largest_sort(nums, 2) == [6, 5]
    assert kth_largest(nums, 2) == 5
    assert k_closest_points([(1, 3), (-2, 2), (5, 8), (0, 1)], 2) == [(0, 1), (-2, 2)]


# =========================================================================== max-heap
# No max-heap in heapq (before 3.14): push negated values.

def last_stone_weight(stones: list[int]) -> int:
    heap = [-s for s in stones]
    heapq.heapify(heap)  # O(n), cheaper than n pushes
    while len(heap) > 1:
        a, b = -heapq.heappop(heap), -heapq.heappop(heap)
        if a != b:
            heapq.heappush(heap, -(a - b))
    return -heap[0] if heap else 0


def demo_max_heap():
    assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1
    assert last_stone_weight([1, 1]) == 0


# =========================================================================== k-way merge

def merge_k_sorted_manual(lists: list[list[int]]) -> list[int]:
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]  # (value, list idx, elem idx)
    heapq.heapify(heap)
    out = []
    while heap:
        val, i, j = heapq.heappop(heap)
        out.append(val)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return out


def merge_k_sorted(lists: list[list[int]]) -> list[int]:
    return list(heapq.merge(*lists))  # lazy generator, O(N log k)


def demo_merge():
    lists = [[1, 4, 5], [1, 3, 4], [2, 6], []]
    assert merge_k_sorted(lists) == merge_k_sorted_manual(lists) == [1, 1, 2, 3, 4, 4, 5, 6]


# =========================================================================== tie-breakers
# Heap entries are compared as tuples. If priorities tie, Python compares the NEXT field,
# and objects like dicts can't be compared -> TypeError. Add a counter as a tie-breaker.

def process_tasks(tasks: list[tuple[int, dict]]) -> list[str]:
    heap: list[tuple[int, int, dict]] = []
    seq = count()  # monotonically increasing; also makes equal priorities FIFO
    for priority, task in tasks:
        heapq.heappush(heap, (priority, next(seq), task))
    return [heapq.heappop(heap)[2]["name"] for _ in range(len(heap))]


def demo_tie_breakers():
    tasks = [(2, {"name": "b"}), (1, {"name": "a"}), (2, {"name": "c"})]
    assert process_tasks(tasks) == ["a", "b", "c"]
    try:
        heapq.heapify([(1, {"x": 1}), (1, {"y": 2})])
    except TypeError:
        pass  # this is exactly the bug the counter prevents


# =========================================================================== two heaps: running median

class MedianFinder:
    """lo = max-heap (negated) of the smaller half, hi = min-heap of the larger half."""

    def __init__(self):
        self.lo: list[int] = []
        self.hi: list[int] = []

    def add(self, x: int) -> None:
        heapq.heappush(self.lo, -x)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))  # move lo's max to hi
        if len(self.hi) > len(self.lo):  # keep lo the same size or one bigger
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def median(self) -> float:
        if len(self.lo) > len(self.hi):
            return float(-self.lo[0])
        return (-self.lo[0] + self.hi[0]) / 2


def demo_running_median():
    mf, seen = MedianFinder(), []
    for x in [5, 15, 1, 3, 8]:
        mf.add(x)
        seen.append(x)
        s = sorted(seen)
        n = len(s)
        expected = s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
        assert mf.median() == expected


# =========================================================================== scheduling: meeting rooms

def min_meeting_rooms(intervals: list[tuple[int, int]]) -> int:
    ends: list[int] = []  # end times of rooms currently in use
    for start, end in sorted(intervals):
        if ends and ends[0] <= start:
            heapq.heapreplace(ends, end)  # reuse the room that frees up earliest (pop + push)
        else:
            heapq.heappush(ends, end)
    return len(ends)


def demo_meeting_rooms():
    assert min_meeting_rooms([(0, 30), (5, 10), (15, 20)]) == 2
    assert min_meeting_rooms([(7, 10), (2, 4)]) == 1
    assert min_meeting_rooms([]) == 0


# =========================================================================== Dijkstra

def dijkstra(n: int, edges: list[tuple[int, int, int]], src: int) -> list[float]:
    graph: defaultdict[int, list[tuple[int, int]]] = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [float("inf")] * n
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:  # stale entry ("lazy deletion"): a shorter path was already found
            continue
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    return dist


def demo_dijkstra():
    edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
    assert dijkstra(5, edges, 0) == [0, 3, 1, 4, float("inf")]


if __name__ == "__main__":
    demo_top_k()
    demo_max_heap()
    demo_merge()
    demo_tie_breakers()
    demo_running_median()
    demo_meeting_rooms()
    demo_dijkstra()
    print("02_heapq_in_interviews: all checks passed")

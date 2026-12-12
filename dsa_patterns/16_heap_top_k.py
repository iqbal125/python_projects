"""
Heap / Top-K

When to use (signals in the problem statement):
    - "K largest / K smallest / K most frequent / K closest"
    - "Merge K sorted lists / arrays"
    - "Median of a data stream", running order statistics
    - Repeatedly need the current min/max while items are added (scheduling, simulation)
Core idea:
    heapq is a MIN-heap on a plain list. For the K LARGEST, keep a min-heap of size K:
    the root is the smallest of the K best, so anything bigger replaces it.
    Max-heap: push negated values. Tie-break with tuples: (priority, tiebreak, item).
    Two heaps (max-heap of lower half, min-heap of upper half) give a running median.
Complexity: push/pop O(log n), heapify O(n), peek heap[0] O(1);
    top-k with size-k heap O(n log k)
Common pitfalls:
    - heapq has no max-heap: negate numbers (can't negate strings -> wrap or invert)
    - Pushing tuples whose 2nd element isn't comparable (ListNode) -> add an index tiebreak
    - heap[0] is the min, but heap[1] is NOT necessarily the second smallest
Practice (NeetCode 150): Kth Largest Element in a Stream, Last Stone Weight,
    K Closest Points to Origin, Kth Largest Element in an Array, Task Scheduler,
    Design Twitter, Find Median from Data Stream, Merge K Sorted Lists, Top K Frequent
"""
import heapq
from collections import Counter


# ---------------------------------------------------------------------------
# TEMPLATE: top-k largest with a size-k min-heap
# ---------------------------------------------------------------------------
def top_k_largest(nums: list[int], k: int) -> list[int]:
    heap: list[int] = []                      # 1. min-heap holding the k best so far
    for x in nums:
        if len(heap) < k:
            heapq.heappush(heap, x)           # 2. fill up to k
        elif x > heap[0]:                     # 3. beats the weakest of the k best
            heapq.heapreplace(heap, x)        #    pop min + push x in one O(log k) op
    return sorted(heap, reverse=True)         # 4. heap holds the answer (unordered)
    # shortcut: heapq.nlargest(k, nums)


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def last_stone_weight(stones: list[int]) -> int:
    """Max-heap via negation."""
    heap = [-s for s in stones]
    heapq.heapify(heap)                       # O(n)
    while len(heap) > 1:
        a = -heapq.heappop(heap)
        b = -heapq.heappop(heap)
        if a != b:
            heapq.heappush(heap, -(a - b))
    return -heap[0] if heap else 0


def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    """Size-k MAX-heap on distance (negated) -> evict the farthest."""
    heap: list[tuple[int, int, int]] = []
    for x, y in points:
        d = x * x + y * y                     # no sqrt needed for comparison
        heapq.heappush(heap, (-d, x, y))
        if len(heap) > k:
            heapq.heappop(heap)               # removes the farthest
    return [[x, y] for _, x, y in heap]


def top_k_frequent_words(words: list[str], k: int) -> list[str]:
    """Tuple tiebreak: sort by (-count, word) -> higher count first, then alphabetical."""
    counts = Counter(words)
    return [w for _, w in heapq.nsmallest(k, ((-c, w) for w, c in counts.items()))]


def merge_k_sorted(lists: list[list[int]]) -> list[int]:
    """K-way merge: heap holds the current head of each list.
    (value, list_index, element_index) -- list_index breaks ties so we never
    compare non-comparable payloads (e.g. ListNode objects)."""
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
    heapq.heapify(heap)
    out: list[int] = []
    while heap:
        val, i, j = heapq.heappop(heap)
        out.append(val)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return out                                # also: list(heapq.merge(*lists))


class MedianFinder:
    """Two heaps: `low` is a max-heap (negated) of the smaller half,
    `high` a min-heap of the larger half. len(low) == len(high) or len(high) + 1."""

    def __init__(self) -> None:
        self.low: list[int] = []
        self.high: list[int] = []

    def add_num(self, num: int) -> None:
        heapq.heappush(self.low, -num)
        heapq.heappush(self.high, -heapq.heappop(self.low))   # move low's max to high
        if len(self.high) > len(self.low):                    # rebalance sizes
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def find_median(self) -> float:
        if len(self.low) > len(self.high):
            return float(-self.low[0])
        return (-self.low[0] + self.high[0]) / 2


if __name__ == "__main__":
    assert top_k_largest([3, 2, 1, 5, 6, 4], 2) == [6, 5] == heapq.nlargest(2, [3, 2, 1, 5, 6, 4])
    assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1
    assert sorted(k_closest([[3, 3], [5, -1], [-2, 4]], 2)) == [[-2, 4], [3, 3]]
    assert top_k_frequent_words(["i", "love", "leetcode", "i", "love", "coding"], 2) == ["i", "love"]
    assert merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6], []]) == [1, 1, 2, 3, 4, 4, 5, 6]
    mf = MedianFinder()
    mf.add_num(1); mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2.0
    for x in (10, -5):
        mf.add_num(x)
    assert mf.find_median() == 2.0             # [-5, 1, 2, 3, 10]
    print("16_heap_top_k.py: all examples passed")

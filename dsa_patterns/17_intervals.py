"""
Intervals

When to use (signals in the problem statement):
    - Input is a list of [start, end] pairs: meetings, bookings, ranges
    - "Merge overlapping", "insert interval", "remove minimum to make non-overlapping"
    - "Minimum number of rooms / platforms", "max concurrent events" -> sweep line
    - "Can a person attend all meetings?"
Core idea:
    Sort by start time; then overlaps can only happen between NEIGHBORS, so a single
    pass comparing each interval with the last merged one suffices.
    For concurrency, either keep a min-heap of end times of active meetings, or
    turn intervals into +1/-1 events and sweep them in time order.
Complexity: O(n log n) for sorting, then O(n) (heap version O(n log n))
Common pitfalls:
    - Closed vs half-open: does [1,2] overlap [2,3]? (merge: usually yes; meetings: no)
    - At equal times in a sweep, process END (-1) before START (+1) for half-open meetings
    - Sorting by end vs start: greedy "max non-overlapping" sorts by END
Practice (NeetCode 150): Insert Interval, Merge Intervals, Non-overlapping Intervals,
    Meeting Rooms, Meeting Rooms II, Minimum Interval to Include Each Query
"""
import heapq


# ---------------------------------------------------------------------------
# TEMPLATE: sort + merge
# ---------------------------------------------------------------------------
def merge(intervals: list[list[int]]) -> list[list[int]]:
    merged: list[list[int]] = []
    for start, end in sorted(intervals):      # 1. sort by start
        if merged and start <= merged[-1][1]: # 2. overlaps the last merged interval
            merged[-1][1] = max(merged[-1][1], end)   # 3. extend (end may be smaller!)
        else:
            merged.append([start, end])       # 4. gap -> start a new interval
    return merged


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def insert(intervals: list[list[int]], new: list[int]) -> list[list[int]]:
    """Input already sorted & non-overlapping: three phases, O(n)."""
    out, i, n = [], 0, len(intervals)
    while i < n and intervals[i][1] < new[0]:     # entirely before new
        out.append(intervals[i]); i += 1
    start, end = new
    while i < n and intervals[i][0] <= end:       # overlapping -> absorb
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    out.append([start, end])
    out.extend(intervals[i:])                     # entirely after new
    return out


def can_attend_all(intervals: list[list[int]]) -> bool:
    """Meeting Rooms: any overlap between neighbors after sorting? (half-open)"""
    intervals = sorted(intervals)
    return all(a[1] <= b[0] for a, b in zip(intervals, intervals[1:]))


def min_meeting_rooms_heap(intervals: list[list[int]]) -> int:
    """Min-heap of end times of rooms in use; reuse a room if its meeting ended."""
    ends: list[int] = []
    for start, end in sorted(intervals):
        if ends and ends[0] <= start:             # earliest-ending room is free
            heapq.heapreplace(ends, end)
        else:
            heapq.heappush(ends, end)             # need a new room
    return len(ends)


def min_meeting_rooms_sweep(intervals: list[list[int]]) -> int:
    """Sweep line: +1 at start, -1 at end. Tuples sort (t, -1) before (t, +1),
    so a meeting ending at t frees its room before one starting at t takes it."""
    events = sorted([(s, 1) for s, _ in intervals] + [(e, -1) for _, e in intervals])
    active = best = 0
    for _, delta in events:
        active += delta
        best = max(best, active)
    return best


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    """Min removals = n - max non-overlapping set; greedy keeps earliest END."""
    kept_end = float("-inf")
    removed = 0
    for start, end in sorted(intervals, key=lambda iv: iv[1]):
        if start >= kept_end:
            kept_end = end
        else:
            removed += 1
    return removed


if __name__ == "__main__":
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge([[1, 10], [2, 3]]) == [[1, 10]]
    assert insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]
    assert not can_attend_all([[0, 30], [5, 10], [15, 20]])
    assert can_attend_all([[7, 10], [2, 4]])
    for meetings, rooms in [([[0, 30], [5, 10], [15, 20]], 2), ([[7, 10], [2, 4]], 1),
                            ([[1, 5], [5, 10], [2, 7], [3, 9]], 3)]:
        assert min_meeting_rooms_heap(meetings) == min_meeting_rooms_sweep(meetings) == rooms
    assert erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]) == 2
    print("17_intervals.py: all examples passed")

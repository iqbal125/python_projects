"""
Greedy

When to use (signals in the problem statement):
    - Optimization where a locally best choice never needs to be undone
    - "Maximum subarray", "can you reach the end", "minimum jumps"
    - Scheduling: "maximum number of non-overlapping intervals", "min arrows"
    - Problem has a natural sort order (by end time, by ratio, by deadline)
Core idea:
    Make the choice that looks best right now and never revisit it. Greedy is only
    correct if you can argue it: usually an EXCHANGE ARGUMENT (any optimal solution
    can be transformed to include the greedy choice without getting worse) or a
    "stays ahead" argument (greedy is never behind after each step).
    If you can't justify it, try a small counterexample, then fall back to DP.
Complexity: usually O(n) or O(n log n) (sorting)
Common pitfalls:
    - Applying greedy where it fails (coin change with coins [1, 3, 4], amount 6)
    - Kadane with all-negative arrays: start best at nums[0], not 0
    - Sorting by the wrong key (start vs end time)
Practice (NeetCode 150): Maximum Subarray, Jump Game, Jump Game II, Gas Station,
    Hand of Straights, Merge Triplets to Form Target Triplet, Partition Labels,
    Valid Parenthesis String
"""


# ---------------------------------------------------------------------------
# TEMPLATE: single pass, keep the best "current state" + global best
# ---------------------------------------------------------------------------
def max_subarray(nums: list[int]) -> int:
    """Kadane's algorithm.
    Why greedy works: a subarray ending at i either extends the best one ending at
    i-1 or starts fresh at i. If the running sum is negative, it can only hurt any
    future subarray, so dropping it is never worse."""
    current = best = nums[0]                  # 1. handles all-negative input
    for x in nums[1:]:
        current = max(x, current + x)         # 2. extend or restart
        best = max(best, current)             # 3. track global best
    return best


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def can_jump(nums: list[int]) -> bool:
    """Why greedy works: the set of reachable indices is always a prefix [0, reach],
    so tracking the furthest reach is enough."""
    reach = 0
    for i, step in enumerate(nums):
        if i > reach:                         # stuck before i
            return False
        reach = max(reach, i + step)
    return True


def min_jumps(nums: list[int]) -> int:
    """Jump Game II as implicit BFS levels: [start, end] is reachable in `jumps` jumps.
    Why greedy works: the next level is every index reachable from the current
    level; taking the farthest boundary loses nothing."""
    jumps = end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == end:                          # finished this level -> must jump
            jumps += 1
            end = farthest
    return jumps


def max_non_overlapping(intervals: list[list[int]]) -> int:
    """Interval scheduling: sort by END and take whatever fits.
    Why greedy works (exchange argument): the interval ending first leaves the most
    room. Any optimal schedule's first interval can be swapped for it without
    causing overlaps, so some optimal schedule agrees with greedy."""
    count, last_end = 0, float("-inf")
    for start, end in sorted(intervals, key=lambda iv: iv[1]):
        if start >= last_end:
            count += 1
            last_end = end
    return count


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    """Gas Station. Why greedy works: if total gas >= total cost a solution exists;
    if the tank goes negative at i, no start in [start, i] works (each had a
    non-negative tank on arrival), so restart at i + 1."""
    if sum(gas) < sum(cost):
        return -1
    tank = start = 0
    for i, (g, c) in enumerate(zip(gas, cost)):
        tank += g - c
        if tank < 0:
            start, tank = i + 1, 0
    return start


def partition_labels(s: str) -> list[int]:
    """Extend the current part to the last occurrence of every char inside it."""
    last = {ch: i for i, ch in enumerate(s)}
    sizes, start, end = [], 0, 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:                          # every char so far ends inside the part
            sizes.append(end - start + 1)
            start = i + 1
    return sizes


if __name__ == "__main__":
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([-3, -1, -2]) == -1
    assert can_jump([2, 3, 1, 1, 4]) and not can_jump([3, 2, 1, 0, 4])
    assert min_jumps([2, 3, 1, 1, 4]) == 2 and min_jumps([0]) == 0
    assert max_non_overlapping([[1, 2], [2, 3], [3, 4], [1, 3]]) == 3
    assert max_non_overlapping([[1, 10], [2, 3], [4, 5], [6, 7]]) == 3
    assert can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    assert can_complete_circuit([2, 3, 4], [3, 4, 3]) == -1
    assert partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]
    print("21_greedy.py: all examples passed")

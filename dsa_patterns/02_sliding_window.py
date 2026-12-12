"""
Sliding Window

When to use (signals in the problem statement):
    - "Contiguous subarray / substring"
    - "Longest / shortest / count of subarrays such that <condition>"
    - "Window of size k", "at most k distinct", "without repeating characters"
    - Condition is MONOTONIC: if a window is valid, shrinking it keeps it valid
      (or growing it keeps it invalid) -- that's what makes shrinking safe
Core idea:
    Maintain a window [left, right]. Expand right one step at a time, update state;
    while the window violates the condition, shrink from the left. Each index enters
    and leaves the window at most once -> O(n).
    "Exactly K" = atMost(K) - atMost(K - 1).
Complexity: O(n) time, O(k) or O(alphabet) space
Common pitfalls:
    - Not valid with negative numbers for sum-based windows (use prefix sums instead)
    - Updating the answer in the wrong place (after shrinking for "longest",
      inside the shrink loop for "shortest")
    - Forgetting to delete zero-count keys when using len(counter) as "distinct"
Practice (NeetCode 150): Best Time to Buy and Sell Stock, Longest Substring Without
    Repeating Characters, Longest Repeating Character Replacement, Permutation in String,
    Minimum Window Substring, Sliding Window Maximum
"""
from collections import Counter, defaultdict


# ---------------------------------------------------------------------------
# TEMPLATE A: fixed-size window
# ---------------------------------------------------------------------------
def fixed_window_max_sum(nums: list[int], k: int) -> int:
    window = sum(nums[:k])                  # 1. build the first window
    best = window
    for right in range(k, len(nums)):       # 2. slide: add new right, drop old left
        window += nums[right] - nums[right - k]
        best = max(best, window)            # 3. record answer for each window
    return best


# ---------------------------------------------------------------------------
# TEMPLATE B: variable-size window ("expand right, shrink left")
# ---------------------------------------------------------------------------
def variable_window_template(s: str, k: int) -> int:
    """Longest substring with at most k distinct characters."""
    counts: dict[str, int] = defaultdict(int)
    left = best = 0
    for right, ch in enumerate(s):          # 1. expand: include s[right]
        counts[ch] += 1
        while len(counts) > k:              # 2. shrink while window is INVALID
            counts[s[left]] -= 1
            if counts[s[left]] == 0:
                del counts[s[left]]         #    keep len(counts) == #distinct
            left += 1
        best = max(best, right - left + 1)  # 3. window now valid -> record
    return best


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def length_of_longest_substring(s: str) -> int:
    """Longest substring without repeating chars (jump left using last-seen index)."""
    last_seen: dict[str, int] = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:   # duplicate inside window
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


def character_replacement(s: str, k: int) -> int:
    """Longest Repeating Character Replacement: window valid if len - maxfreq <= k."""
    counts: Counter[str] = Counter()
    left = max_freq = best = 0
    for right, ch in enumerate(s):
        counts[ch] += 1
        max_freq = max(max_freq, counts[ch])   # never needs decreasing (can't beat old best)
        while (right - left + 1) - max_freq > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


def min_window(s: str, t: str) -> str:
    """Minimum Window Substring: shortest -> record answer INSIDE the shrink loop."""
    need = Counter(t)
    missing = len(t)                     # chars of t still not covered
    left = 0
    best = (float("inf"), 0, 0)
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1                    # negative = surplus
        while missing == 0:              # window valid -> try to shrink
            if right - left + 1 < best[0]:
                best = (right - left + 1, left, right + 1)
            need[s[left]] += 1
            if need[s[left]] > 0:        # we just removed a needed char
                missing += 1
            left += 1
    return s[best[1]:best[2]] if best[0] != float("inf") else ""


def subarrays_with_k_distinct(nums: list[int], k: int) -> int:
    """Count subarrays with EXACTLY k distinct = atMost(k) - atMost(k-1)."""
    def at_most(k: int) -> int:
        counts: dict[int, int] = defaultdict(int)
        left = total = 0
        for right, x in enumerate(nums):
            counts[x] += 1
            while len(counts) > k:
                counts[nums[left]] -= 1
                if counts[nums[left]] == 0:
                    del counts[nums[left]]
                left += 1
            total += right - left + 1    # all subarrays ending at right are valid
        return total
    return at_most(k) - at_most(k - 1)


if __name__ == "__main__":
    assert fixed_window_max_sum([2, 1, 5, 1, 3, 2], 3) == 9
    assert variable_window_template("eceba", 2) == 3
    assert variable_window_template("aa", 1) == 2
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("abba") == 2
    assert length_of_longest_substring("") == 0
    assert character_replacement("AABABBA", 1) == 4
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "aa") == ""
    assert subarrays_with_k_distinct([1, 2, 1, 2, 3], 2) == 7
    print("02_sliding_window.py: all examples passed")

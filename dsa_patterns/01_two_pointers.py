"""
Two Pointers

When to use (signals in the problem statement):
    - Input is a SORTED array/string (or sorting it is cheap and allowed)
    - "Find a pair / triplet that sums to X", "is it a palindrome"
    - "In place", "O(1) extra space", "remove duplicates", "partition"
    - Two sequences to merge or compare
    - Linked list cycle / middle (fast & slow variant)
Core idea:
    Keep two indices and move them according to a rule so every step discards
    candidates that cannot be the answer. Opposite-ends pointers converge toward
    the middle; same-direction pointers use a "write" (slow) and "read" (fast) index.
Complexity: O(n) time (O(n log n) if you must sort first), O(1) extra space
Common pitfalls:
    - Using `<=` vs `<` in the loop condition (can the pointers meet / overlap?)
    - Forgetting to skip duplicates in 3Sum-style problems
    - Moving the wrong pointer: think about which side can still improve the answer
Practice (NeetCode 150): Valid Palindrome, Two Sum II, 3Sum, Container With Most Water,
    Trapping Rain Water
"""


# ---------------------------------------------------------------------------
# TEMPLATE 1: opposite ends (sorted input)
# ---------------------------------------------------------------------------
def opposite_ends_template(arr: list[int], target: int) -> tuple[int, int] | None:
    left, right = 0, len(arr) - 1          # 1. start at both ends
    while left < right:                     # 2. stop when they meet (pair needs 2 items)
        current = arr[left] + arr[right]    # 3. evaluate the current pair
        if current == target:               # 4. found it
            return left, right
        if current < target:                # 5. too small -> only moving left up can help
            left += 1
        else:                               # 6. too big -> only moving right down can help
            right -= 1
    return None


# ---------------------------------------------------------------------------
# TEMPLATE 2: same direction (slow = write index, fast = read index)
# ---------------------------------------------------------------------------
def same_direction_template(arr: list[int], keep) -> int:
    slow = 0                                # 1. next position to write a kept element
    for fast in range(len(arr)):            # 2. fast scans every element
        if keep(arr, slow, fast):           # 3. decide whether arr[fast] belongs in the output
            arr[slow] = arr[fast]           # 4. write it and advance the write head
            slow += 1
    return slow                             # 5. arr[:slow] is the result


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def is_palindrome(s: str) -> bool:
    """Valid Palindrome: ignore non-alphanumerics and case."""
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
        elif not s[right].isalnum():
            right -= 1
        else:
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
    return True


def three_sum(nums: list[int]) -> list[list[int]]:
    """All unique triplets summing to 0. Fix one element, two-pointer the rest."""
    nums = sorted(nums)
    result: list[list[int]] = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:    # skip duplicate anchors
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                while left < right and nums[left] == nums[left - 1]:  # skip dup seconds
                    left += 1
    return result


def max_area(heights: list[int]) -> int:
    """Container With Most Water: move the shorter wall (the taller can't help it)."""
    left, right, best = 0, len(heights) - 1, 0
    while left < right:
        best = max(best, (right - left) * min(heights[left], heights[right]))
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best


def remove_duplicates_sorted(nums: list[int]) -> int:
    """Remove dups from sorted array in place; return new length."""
    return same_direction_template(
        nums, lambda arr, slow, fast: slow == 0 or arr[fast] != arr[slow - 1]
    )


def has_cycle_fast_slow(next_index: list[int], start: int = 0) -> bool:
    """Fast/slow on an implicit linked list (next_index[i] = next node, -1 = end)."""
    slow = fast = start
    while fast != -1 and next_index[fast] != -1:
        slow = next_index[slow]
        fast = next_index[next_index[fast]]   # fast moves 2 steps
        if slow == fast:
            return True
    return False


def merge_sorted(a: list[int], b: list[int]) -> list[int]:
    """Merge two sorted lists with one pointer into each."""
    i = j = 0
    out: list[int] = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:                       # <= keeps the merge stable
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    out.extend(a[i:])                          # one of these is empty
    out.extend(b[j:])
    return out


if __name__ == "__main__":
    assert opposite_ends_template([1, 2, 4, 7, 11], 15) == (2, 4)
    assert opposite_ends_template([1, 2, 3], 100) is None
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("race a car")
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    arr = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates_sorted(arr)
    assert arr[:k] == [0, 1, 2, 3, 4]
    assert has_cycle_fast_slow([1, 2, 3, 1])
    assert not has_cycle_fast_slow([1, 2, 3, -1])
    assert merge_sorted([1, 3, 5], [2, 4, 6, 8]) == [1, 2, 3, 4, 5, 6, 8]
    print("01_two_pointers.py: all examples passed")

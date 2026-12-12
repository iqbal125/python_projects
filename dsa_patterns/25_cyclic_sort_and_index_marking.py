"""
Cyclic Sort and Index Marking

When to use (signals in the problem statement):
    - Array of n numbers in the range 1..n (or 0..n)
    - "Find the missing / duplicate / all missing / all duplicates number(s)"
    - "First missing positive" with O(n) time and O(1) extra space
    - Values can be used as INDICES into the same array
Core idea:
    Cyclic sort: value v belongs at index v - 1. Swap each element into its home
    until the current slot holds the right value (or a duplicate). Afterwards,
    any index i with nums[i] != i + 1 reveals a missing/duplicate value.
    Index marking: for each value v, flip nums[v - 1] negative to record "v seen";
    positive slots afterwards are missing values; an already-negative slot means v
    is a duplicate.
Complexity: O(n) time (each swap places one value permanently), O(1) extra space
Common pitfalls:
    - Infinite swap loops with duplicates: swap only if nums[home] != nums[i]
    - Index marking: use abs(nums[i]) because the slot may already be negated
    - Python's tuple swap `a[i], a[a[i]-1] = ...` evaluates targets left to right:
      assign to a precomputed `j` to avoid indexing with the already-changed a[i]
    - Mutates the input; restore or copy if the caller needs it
Practice (NeetCode 150): Find the Duplicate Number (also Floyd's), Missing Number;
    (related) First Missing Positive, Find All Numbers Disappeared in an Array,
    Find All Duplicates in an Array, Set Mismatch
"""


# ---------------------------------------------------------------------------
# TEMPLATE: cyclic sort for values in 1..n
# ---------------------------------------------------------------------------
def cyclic_sort(nums: list[int]) -> list[int]:
    i = 0
    while i < len(nums):
        j = nums[i] - 1                       # 1. home index of the current value
        if 0 <= j < len(nums) and nums[i] != nums[j]:   # 2. in range and not already home/dup
            nums[i], nums[j] = nums[j], nums[i]          # 3. send it home (don't advance i)
        else:
            i += 1                            # 4. slot settled (correct, dup, or out of range)
    return nums


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def first_missing_positive(nums: list[int]) -> int:
    """Ignore values outside 1..n (cyclic_sort's range check), then scan."""
    cyclic_sort(nums)
    for i, x in enumerate(nums):
        if x != i + 1:
            return i + 1
    return len(nums) + 1


def find_disappeared(nums: list[int]) -> list[int]:
    """Index marking: negative sign at index v-1 means 'v was seen'."""
    for x in nums:
        idx = abs(x) - 1                      # abs: slot may already be negated
        if nums[idx] > 0:
            nums[idx] = -nums[idx]
    return [i + 1 for i, x in enumerate(nums) if x > 0]


def find_duplicates(nums: list[int]) -> list[int]:
    """Seeing an already-negative slot means its value appeared twice."""
    dups = []
    for x in nums:
        idx = abs(x) - 1
        if nums[idx] < 0:
            dups.append(abs(x))
        else:
            nums[idx] = -nums[idx]
    return dups


def find_error_nums(nums: list[int]) -> list[int]:
    """Set Mismatch: one duplicated, one missing -> [duplicate, missing]."""
    cyclic_sort(nums)
    for i, x in enumerate(nums):
        if x != i + 1:
            return [x, i + 1]                 # dup sits in the missing number's slot
    return []


def find_duplicate_floyd(nums: list[int]) -> int:
    """No mutation, O(1) space: treat i -> nums[i] as a linked list; the duplicate
    value is the entrance of the cycle (see 08_linked_list.py)."""
    slow = fast = nums[0]
    while True:
        slow, fast = nums[slow], nums[nums[fast]]
        if slow == fast:
            break
    slow = nums[0]
    while slow != fast:
        slow, fast = nums[slow], nums[fast]
    return slow


if __name__ == "__main__":
    assert cyclic_sort([3, 1, 5, 4, 2]) == [1, 2, 3, 4, 5]
    assert first_missing_positive([1, 2, 0]) == 3
    assert first_missing_positive([3, 4, -1, 1]) == 2
    assert first_missing_positive([7, 8, 9, 11, 12]) == 1
    assert first_missing_positive([1, 1]) == 2
    assert find_disappeared([4, 3, 2, 7, 8, 2, 3, 1]) == [5, 6]
    assert sorted(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1])) == [2, 3]
    assert find_error_nums([1, 2, 2, 4]) == [2, 3]
    assert find_error_nums([3, 2, 3, 4, 6, 5]) == [3, 1]
    assert find_duplicate_floyd([1, 3, 4, 2, 2]) == 2
    assert find_duplicate_floyd([3, 1, 3, 4, 2]) == 3
    print("25_cyclic_sort_and_index_marking.py: all examples passed")

"""
Monotonic Stack

When to use (signals in the problem statement):
    - "Next greater / next smaller element", "previous greater / smaller"
    - "How many days until a warmer temperature"
    - "Largest rectangle", "trapping rain water", "stock span"
    - For each element you need the nearest element to the left/right that beats it
Core idea:
    Keep a stack whose values are monotonic (e.g. decreasing). When a new element
    breaks the order, pop: each popped element has just found its "next greater"
    (the new element). Each index is pushed and popped once -> O(n).
    Store INDICES, not values, so you can compute distances/widths.
Complexity: O(n) time, O(n) space
Common pitfalls:
    - Strict vs non-strict comparison (< vs <=) matters with duplicates
    - Forgetting to flush the stack at the end (append a sentinel like 0 height)
    - Storing values when you need indices
Practice (NeetCode 150): Daily Temperatures, Car Fleet, Largest Rectangle in Histogram,
    Min Stack (related), Evaluate Reverse Polish Notation (plain stack)
"""


# ---------------------------------------------------------------------------
# TEMPLATE: next greater element (decreasing stack of indices)
# ---------------------------------------------------------------------------
def next_greater_template(nums: list[int]) -> list[int]:
    result = [-1] * len(nums)               # 1. default when no greater element exists
    stack: list[int] = []                   # 2. indices whose answer is still unknown;
                                            #    their values are decreasing bottom->top
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:    # 3. x is the "next greater" for these
            result[stack.pop()] = x
        stack.append(i)                     # 4. i waits for its own next greater
    return result


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def daily_temperatures(temps: list[int]) -> list[int]:
    """Days until a warmer temperature: distance instead of value."""
    answer = [0] * len(temps)
    stack: list[int] = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer


def next_greater_circular(nums: list[int]) -> list[int]:
    """Circular array: iterate twice (i mod n), only push during the first pass."""
    n = len(nums)
    result = [-1] * n
    stack: list[int] = []
    for i in range(2 * n):
        x = nums[i % n]
        while stack and nums[stack[-1]] < x:
            result[stack.pop()] = x
        if i < n:
            stack.append(i)
    return result


def largest_rectangle_area(heights: list[int]) -> int:
    """Increasing stack. When a bar is popped, the current index is its right limit
    and the new stack top is its left limit."""
    stack: list[int] = []                   # indices with increasing heights
    best = 0
    for i, h in enumerate(heights + [0]):   # sentinel 0 flushes the stack
        while stack and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            left = stack[-1] if stack else -1   # first smaller bar to the left
            best = max(best, height * (i - left - 1))
        stack.append(i)
    return best


def trap_rain_water(height: list[int]) -> int:
    """Water trapped: each pop closes a 'bowl' bounded by stack top and current bar."""
    stack: list[int] = []
    water = 0
    for i, h in enumerate(height):
        while stack and height[stack[-1]] < h:
            bottom = stack.pop()
            if not stack:                   # no left wall -> water spills
                break
            left = stack[-1]
            width = i - left - 1
            water += width * (min(height[left], h) - height[bottom])
        stack.append(i)
    return water


if __name__ == "__main__":
    assert next_greater_template([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert next_greater_circular([1, 2, 1]) == [2, -1, 2]
    assert largest_rectangle_area([2, 1, 5, 6, 2, 3]) == 10
    assert largest_rectangle_area([2, 4]) == 4
    assert trap_rain_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap_rain_water([4, 2, 0, 3, 2, 5]) == 9
    print("06_monotonic_stack.py: all examples passed")

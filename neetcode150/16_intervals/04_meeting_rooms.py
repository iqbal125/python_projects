"""
Meeting Rooms  [Easy]  LeetCode #252
https://leetcode.com/problems/meeting-rooms/
Pattern: Sort by start, check neighbours

Prompt:
    Given meeting time intervals [start, end] (as plain lists), return True if one
    person could attend all of them, i.e. no two meetings overlap. A meeting ending at
    time t and another starting at t do not conflict.

Examples:
    can_attend_meetings([[0, 30], [5, 10], [15, 20]]) -> False
    can_attend_meetings([[7, 10], [2, 4]]) -> True

Constraints:
    - 0 <= len(intervals) <= 10^4
    - 0 <= start < end <= 10^6

Target complexity: O(n log n) time, O(1) extra space
Hint: After sorting, only adjacent meetings can conflict.
"""


def can_attend_meetings(intervals: list[list[int]]) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[0, 30], [5, 10], [15, 20]],), False),
        (([[7, 10], [2, 4]],), True),
        (([],), True),
        (([[1, 5], [5, 10]],), True),
        (([[1, 5], [4, 6]],), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = can_attend_meetings(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  can_attend_meetings{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

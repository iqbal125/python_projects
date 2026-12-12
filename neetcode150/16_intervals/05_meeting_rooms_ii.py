"""
Meeting Rooms II  [Medium]  LeetCode #253
https://leetcode.com/problems/meeting-rooms-ii/
Pattern: Sweep line / min-heap of end times

Prompt:
    Given meeting time intervals [start, end] (as plain lists), return the minimum
    number of conference rooms required so every meeting has a room. A room freed at
    time t can be reused by a meeting starting at t.

Examples:
    min_meeting_rooms([[0, 30], [5, 10], [15, 20]]) -> 2
    min_meeting_rooms([[7, 10], [2, 4]]) -> 1

Constraints:
    - 0 <= len(intervals) <= 10^4
    - 0 <= start < end <= 10^6

Target complexity: O(n log n) time, O(n) space
Hint: Sort starts and ends separately and sweep - the answer is the max number of meetings running at once.
"""


def min_meeting_rooms(intervals: list[list[int]]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[0, 30], [5, 10], [15, 20]],), 2),
        (([[7, 10], [2, 4]],), 1),
        (([],), 0),
        (([[1, 5], [5, 10]],), 1),
        (([[1, 10], [2, 7], [3, 19], [8, 12], [10, 20], [11, 30]],), 4),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = min_meeting_rooms(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  min_meeting_rooms{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

"""
Merge Two Sorted Lists  [Easy]  LeetCode #21
https://leetcode.com/problems/merge-two-sorted-lists/
Pattern: Dummy head + two pointers

Prompt:
    You get the heads of two linked lists, each sorted in non-decreasing order. Splice
    their nodes together into one sorted list (reuse the existing nodes) and return its
    head.

Examples:
    merge_two_lists(1 -> 2 -> 4, 1 -> 3 -> 4) -> 1 -> 1 -> 2 -> 3 -> 4 -> 4
    merge_two_lists(None, 0) -> 0

Constraints:
    - 0 <= nodes in each list <= 50
    - -100 <= node.val <= 100
    - Both lists are sorted

Target complexity: O(n + m) time, O(1) space
Hint: A dummy head node removes the special case for the first node.
"""


class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next


def build_list(values: list[int]) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head: ListNode | None, limit: int = 10_000) -> list[int]:
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
        if len(out) > limit:
            raise ValueError("list too long - did you create a cycle?")
    return out


def merge_two_lists(list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 4], [1, 3, 4]), [1, 1, 2, 3, 4, 4]),
        (([], []), []),
        (([], [0]), [0]),
        (([5], [1, 2, 3]), [1, 2, 3, 5]),
        (([-3, 0], [-3, 7]), [-3, -3, 0, 7]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = to_list(merge_two_lists(build_list(args[0]), build_list(args[1])))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  merge_two_lists{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

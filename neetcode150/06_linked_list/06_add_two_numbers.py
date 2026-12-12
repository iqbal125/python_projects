"""
Add Two Numbers  [Medium]  LeetCode #2
https://leetcode.com/problems/add-two-numbers/
Pattern: Linked-list traversal with carry

Prompt:
    Two non-negative integers are stored as linked lists of single digits in reverse
    order (the ones digit comes first). Return their sum as a new linked list in the
    same format. Neither input has leading zeros, except the number 0 itself.

Examples:
    add_two_numbers(2 -> 4 -> 3, 5 -> 6 -> 4) -> 7 -> 0 -> 8   # 342 + 465 = 807
    add_two_numbers(0, 0) -> 0

Constraints:
    - 1 <= nodes in each list <= 100
    - 0 <= node.val <= 9

Target complexity: O(max(m, n)) time, O(1) extra space (besides the output)
Hint: Add digit by digit as on paper - and don't forget a carry left over at the very end.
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


def add_two_numbers(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 4, 3], [5, 6, 4]), [7, 0, 8]),
        (([0], [0]), [0]),
        (([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]), [8, 9, 9, 9, 0, 0, 0, 1]),
        (([5], [5]), [0, 1]),
        (([1, 8], [0]), [1, 8]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = to_list(add_two_numbers(build_list(args[0]), build_list(args[1])))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  add_two_numbers{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

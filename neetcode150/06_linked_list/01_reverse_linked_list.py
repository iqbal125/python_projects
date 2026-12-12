"""
Reverse Linked List  [Easy]  LeetCode #206
https://leetcode.com/problems/reverse-linked-list/
Pattern: Iterative pointer reversal

Prompt:
    Given the head of a singly linked list, reverse the list and return the new head.

Examples:
    reverse_list(1 -> 2 -> 3 -> 4 -> 5) -> 5 -> 4 -> 3 -> 2 -> 1
    reverse_list(None) -> None

Constraints:
    - 0 <= number of nodes <= 5000
    - -5000 <= node.val <= 5000

Target complexity: O(n) time, O(1) space
Hint: Track prev, curr and next; flip one arrow per step.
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


def reverse_list(head: ListNode | None) -> ListNode | None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 4, 5],), [5, 4, 3, 2, 1]),
        (([1, 2],), [2, 1]),
        (([],), []),
        (([7],), [7]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = to_list(reverse_list(build_list(*args)))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  reverse_list{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

"""
Remove Nth Node From End of List  [Medium]  LeetCode #19
https://leetcode.com/problems/remove-nth-node-from-end-of-list/
Pattern: Two pointers with a fixed gap

Prompt:
    Remove the n-th node counting from the end of the linked list (n = 1 is the last
    node) and return the head of the resulting list. Try to do it in one pass.

Examples:
    remove_nth_from_end(1 -> 2 -> 3 -> 4 -> 5, 2) -> 1 -> 2 -> 3 -> 5
    remove_nth_from_end(1, 1) -> None

Constraints:
    - 1 <= number of nodes <= 30
    - 0 <= node.val <= 100
    - 1 <= n <= number of nodes

Target complexity: O(n) time (one pass), O(1) space
Hint: Send a lead pointer n steps ahead, then move both until the lead hits the end.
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


def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 4, 5], 2), [1, 2, 3, 5]),
        (([1], 1), []),
        (([1, 2], 1), [1]),
        (([1, 2], 2), [2]),
        (([1, 2, 3], 3), [2, 3]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = to_list(remove_nth_from_end(build_list(args[0]), args[1]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  remove_nth_from_end{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

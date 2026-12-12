"""
Reverse Nodes in k-Group  [Hard]  LeetCode #25
https://leetcode.com/problems/reverse-nodes-in-k-group/
Pattern: In-place reversal of fixed-size groups

Prompt:
    Reverse the nodes of a linked list `k` at a time and return the new head. If fewer
    than `k` nodes remain at the end, leave them in their original order. Relink the
    nodes - don't change their values.

Examples:
    reverse_k_group(1 -> 2 -> 3 -> 4 -> 5, 2) -> 2 -> 1 -> 4 -> 3 -> 5
    reverse_k_group(1 -> 2 -> 3 -> 4 -> 5, 3) -> 3 -> 2 -> 1 -> 4 -> 5

Constraints:
    - 1 <= k <= number of nodes <= 5000
    - 0 <= node.val <= 1000

Target complexity: O(n) time, O(1) extra space
Hint: Check that k nodes remain, reverse just that group, then hook it to the previous group's tail.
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


def reverse_k_group(head: ListNode | None, k: int) -> ListNode | None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 4, 5], 2), [2, 1, 4, 3, 5]),
        (([1, 2, 3, 4, 5], 3), [3, 2, 1, 4, 5]),
        (([1], 1), [1]),
        (([1, 2, 3, 4], 4), [4, 3, 2, 1]),
        (([1, 2, 3, 4, 5], 1), [1, 2, 3, 4, 5]),
        (([1, 2, 3, 4, 5, 6], 2), [2, 1, 4, 3, 6, 5]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = to_list(reverse_k_group(build_list(args[0]), args[1]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  reverse_k_group{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

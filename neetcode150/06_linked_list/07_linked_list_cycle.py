"""
Linked List Cycle  [Easy]  LeetCode #141
https://leetcode.com/problems/linked-list-cycle/
Pattern: Fast & slow pointers (Floyd)

Prompt:
    Given the head of a linked list, return True if it contains a cycle - that is, if
    following `next` pointers eventually reaches a node already visited - and False
    otherwise.

    Tests build each list from (values, pos), where pos is the index the tail's `next`
    links back to (-1 means no cycle). Only the head is passed to your function.

Examples:
    has_cycle(3 -> 2 -> 0 -> -4 -> back to index 1) -> True
    has_cycle(1) -> False

Constraints:
    - 0 <= number of nodes <= 10^4
    - -10^5 <= node.val <= 10^5

Target complexity: O(n) time, O(1) space
Hint: A fast and a slow runner can only meet if the track loops.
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


def build_cycle_list(values: list[int], pos: int) -> ListNode | None:
    """Build a list whose tail links back to the node at index pos (-1 = no cycle)."""
    nodes = [ListNode(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


def has_cycle(head: ListNode | None) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 2, 0, -4], 1), True),
        (([1, 2], 0), True),
        (([1], -1), False),
        (([], -1), False),
        (([1], 0), True),
        (([1, 2, 3], -1), False),
        (([1, 2, 3, 4, 5], 4), True),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = has_cycle(build_cycle_list(*args))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  has_cycle{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

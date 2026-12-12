"""
Linked List Techniques

When to use (signals in the problem statement):
    - Input is a ListNode head; "reverse", "merge", "reorder", "remove nth from end"
    - "Detect a cycle", "find where the cycle starts", "middle of the list"
    - Operations that may change the head (use a dummy node)
Core idea:
    - Dummy node: a fake node before head so insert/delete at the head is not special.
    - Reverse: walk with prev/curr, flip curr.next to prev.
    - Fast/slow: fast moves 2, slow moves 1 -> slow ends at middle; they meet iff cycle.
    - Merge: dummy + tail pointer, always attach the smaller head.
Complexity: O(n) time, O(1) extra space (recursive reverse uses O(n) stack)
Common pitfalls:
    - Losing the rest of the list: save curr.next BEFORE overwriting it
    - Null checks: `while fast and fast.next`
    - Returning head instead of dummy.next after head may have changed
Practice (NeetCode 150): Reverse Linked List, Merge Two Sorted Lists, Linked List Cycle,
    Reorder List, Remove Nth Node From End, Find the Duplicate Number,
    Merge K Sorted Lists, Reverse Nodes in k-Group
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ListNode:
    val: int = 0
    next: ListNode | None = None


def build(values: list[int]) -> ListNode | None:
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


# ---------------------------------------------------------------------------
# TEMPLATE: dummy node + walk (here: remove all nodes with a given value)
# ---------------------------------------------------------------------------
def remove_elements(head: ListNode | None, val: int) -> ListNode | None:
    dummy = ListNode(0, head)               # 1. dummy before head
    prev = dummy                            # 2. prev = last node we are keeping
    while prev.next:
        if prev.next.val == val:
            prev.next = prev.next.next      # 3. unlink; DON'T advance prev
        else:
            prev = prev.next                # 4. keep node, advance
    return dummy.next                       # 5. real head (may have changed)


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def reverse_iterative(head: ListNode | None) -> ListNode | None:
    prev, curr = None, head
    while curr:
        nxt = curr.next                     # save before overwriting
        curr.next = prev
        prev, curr = curr, nxt
    return prev


def reverse_recursive(head: ListNode | None) -> ListNode | None:
    if head is None or head.next is None:
        return head
    new_head = reverse_recursive(head.next)  # reverse the rest
    head.next.next = head                    # node after head now points back to head
    head.next = None
    return new_head


def middle_node(head: ListNode | None) -> ListNode | None:
    """Second middle for even length (fast starts at head)."""
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow


def cycle_start(head: ListNode | None) -> ListNode | None:
    """Floyd: after meeting, a pointer from head and one from the meeting point
    advance 1 step each and meet at the cycle entrance."""
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            finder = head
            while finder is not slow:
                finder, slow = finder.next, slow.next
            return finder
    return None


def merge_two(a: ListNode | None, b: ListNode | None) -> ListNode | None:
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b                      # attach the leftover
    return dummy.next


def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    """Gap of n between two pointers; dummy handles removing the head."""
    dummy = ListNode(0, head)
    lead = trail = dummy
    for _ in range(n + 1):
        lead = lead.next
    while lead:
        lead, trail = lead.next, trail.next
    trail.next = trail.next.next
    return dummy.next


if __name__ == "__main__":
    assert to_list(remove_elements(build([6, 1, 6, 2, 6]), 6)) == [1, 2]
    assert to_list(reverse_iterative(build([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert to_list(reverse_recursive(build([1, 2, 3]))) == [3, 2, 1]
    assert reverse_iterative(None) is None
    assert middle_node(build([1, 2, 3, 4, 5])).val == 3
    assert middle_node(build([1, 2, 3, 4])).val == 3
    cyc = build([3, 2, 0, -4])
    entry = cyc.next
    cyc.next.next.next.next = entry          # tail -> node with val 2
    assert cycle_start(cyc) is entry
    assert cycle_start(build([1, 2])) is None
    assert to_list(merge_two(build([1, 2, 4]), build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(remove_nth_from_end(build([1]), 1)) == []
    print("08_linked_list.py: all examples passed")

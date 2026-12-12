"""
Merge k Sorted Lists  [Hard]  LeetCode #23
https://leetcode.com/problems/merge-k-sorted-lists/
Pattern: Min-heap (or divide & conquer pairwise merging)

Prompt:
    You get a list of `k` linked-list heads, each list sorted ascending. Merge them all
    into one sorted linked list and return its head.

Examples:
    merge_k_lists([1->4->5, 1->3->4, 2->6]) -> 1->1->2->3->4->4->5->6
    merge_k_lists([]) -> None
    merge_k_lists([None]) -> None

Constraints:
    - 0 <= k <= 10^4
    - 0 <= length of each list <= 500
    - -10^4 <= node.val <= 10^4
    - Total number of nodes <= 10^4

Target complexity: O(N log k) time (N = total nodes), O(k) space
Hint: Keep each list's current head in a min-heap; add a tie-breaker so nodes are never compared.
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


def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[1, 4, 5], [1, 3, 4], [2, 6]],), [1, 1, 2, 3, 4, 4, 5, 6]),
        (([],), []),
        (([[]],), []),
        (([[], [1]],), [1]),
        (([[2], [1], [3]],), [1, 2, 3]),
        (([[-1, 5, 11], [], [6, 10]],), [-1, 5, 6, 10, 11]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = to_list(merge_k_lists([build_list(values) for values in args[0]]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  merge_k_lists{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

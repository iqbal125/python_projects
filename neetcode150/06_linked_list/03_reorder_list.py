"""
Reorder List  [Medium]  LeetCode #143
https://leetcode.com/problems/reorder-list/
Pattern: Find middle + reverse second half + interleave

Prompt:
    Given a list L0 -> L1 -> ... -> Ln-1 -> Ln, rearrange it in place into L0 -> Ln ->
    L1 -> Ln-1 -> L2 -> Ln-2 -> ... Relink the nodes - don't just swap values. The
    function returns nothing; the tests inspect the list starting from the original
    head.

Examples:
    1 -> 2 -> 3 -> 4      becomes  1 -> 4 -> 2 -> 3
    1 -> 2 -> 3 -> 4 -> 5 becomes  1 -> 5 -> 2 -> 4 -> 3

Constraints:
    - 1 <= number of nodes <= 5 * 10^4
    - 1 <= node.val <= 1000

Target complexity: O(n) time, O(1) space
Hint: Split at the middle, reverse the back half, then weave the halves.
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


def reorder_list(head: ListNode | None) -> None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 4],), [1, 4, 2, 3]),
        (([1, 2, 3, 4, 5],), [1, 5, 2, 4, 3]),
        (([1],), [1]),
        (([1, 2],), [1, 2]),
        (([1, 2, 3],), [1, 3, 2]),
        (([1, 2, 3, 4, 5, 6],), [1, 6, 2, 5, 3, 4]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            head = build_list(*args)
            reorder_list(head)
            got = to_list(head)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  reorder_list{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

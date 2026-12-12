"""
Kth Smallest Element in a BST  [Medium]  LeetCode #230
https://leetcode.com/problems/kth-smallest-element-in-a-bst/
Pattern: BST in-order traversal

Prompt:
    Given the root of a binary search tree and an integer k, return the k-th
    smallest value in the tree (k is 1-indexed).

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    kth_smallest([3, 1, 4, None, 2], 1) -> 1
    kth_smallest([5, 3, 6, 2, 4, None, None, 1], 3) -> 3

Constraints:
    - 1 <= k <= number of nodes <= 10^4
    - 0 <= node value <= 10^4

Target complexity: O(h + k) time, O(h) space
Hint: An in-order traversal of a BST visits values in sorted order; stop at the k-th visit.
"""

from __future__ import annotations

from collections import deque


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values: list[int | None]) -> TreeNode | None:
    """Build a tree from LeetCode level-order format (None marks a missing child)."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def tree_to_list(root: TreeNode | None) -> list[int | None]:
    """Level-order list (LeetCode format) with trailing Nones stripped."""
    out: list[int | None] = []
    queue: deque[TreeNode | None] = deque([root] if root else [])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def kth_smallest(root: TreeNode | None, k: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 1, 4, None, 2], 1), 1),
        (([5, 3, 6, 2, 4, None, None, 1], 3), 3),
        (([1], 1), 1),
        (([5, 3, 6, 2, 4, None, None, 1], 6), 6),
        (([3, 1, 4, None, 2], 4), 4),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = kth_smallest(build_tree(args[0]), args[1])
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  kth_smallest{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

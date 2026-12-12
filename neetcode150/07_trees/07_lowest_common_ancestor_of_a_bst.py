"""
Lowest Common Ancestor of a Binary Search Tree  [Medium]  LeetCode #235
https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
Pattern: BST property walk

Prompt:
    Given a binary SEARCH tree and two of its nodes p and q, return their lowest
    common ancestor: the deepest node that has both p and q as descendants
    (a node counts as a descendant of itself).
    The tests pass you real node objects; they compare the value of the node you return.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    root = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
    lowest_common_ancestor(root, p=2, q=8) -> 6
    lowest_common_ancestor(root, p=2, q=4) -> 2
    lowest_common_ancestor([2, 1], p=2, q=1) -> 2

Constraints:
    - 2 <= number of nodes <= 10^5
    - All values are unique; p != q and both exist in the tree

Target complexity: O(h) time, O(1) space
Hint: If p and q are both smaller (or both larger) than the current node, the answer lies on that side.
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


def lowest_common_ancestor(root: TreeNode | None, p: TreeNode, q: TreeNode) -> TreeNode | None:
    pass


# ---------------------------------------------------------------- tests
def _find(root: TreeNode | None, val: int) -> TreeNode | None:
    while root and root.val != val:
        root = root.left if val < root.val else root.right
    return root


def run_tests() -> bool:
    cases = [
        (([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8), 6),
        (([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4), 2),
        (([2, 1], 2, 1), 2),
        (([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5), 4),
        (([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 7, 9), 8),
        (([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 0, 5), 2),
    ]
    passed = 0
    for args, expected in cases:
        try:
            values, p_val, q_val = args
            root = build_tree(values)
            node = lowest_common_ancestor(root, _find(root, p_val), _find(root, q_val))
            got = node.val if node else None
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  lowest_common_ancestor{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

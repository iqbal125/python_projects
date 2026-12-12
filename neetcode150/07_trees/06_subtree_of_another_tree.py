"""
Subtree of Another Tree  [Easy]  LeetCode #572
https://leetcode.com/problems/subtree-of-another-tree/
Pattern: Tree DFS + same-tree check

Prompt:
    Given two binary trees root and sub_root, return True if some node of root
    has a subtree that is exactly identical (structure and values) to sub_root.
    A node's subtree means that node plus ALL of its descendants; root itself
    counts as one of its own subtrees.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    is_subtree([3, 4, 5, 1, 2], [4, 1, 2]) -> True
    is_subtree([3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2]) -> False

Constraints:
    - 1 <= nodes in root <= 2000, 1 <= nodes in sub_root <= 1000
    - -10^4 <= node value <= 10^4

Target complexity: O(m * n) time (simple approach), O(h) space
Hint: For every node in root, ask 'is the tree starting here the same tree as sub_root?'.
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


def is_subtree(root: TreeNode | None, sub_root: TreeNode | None) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 4, 5, 1, 2], [4, 1, 2]), True),
        (([3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2]), False),
        (([1, 1], [1]), True),
        (([1, 2, 3], [1, 2]), False),
        (([12], [2]), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_subtree(build_tree(args[0]), build_tree(args[1]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_subtree{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

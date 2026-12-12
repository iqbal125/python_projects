"""
Balanced Binary Tree  [Easy]  LeetCode #110
https://leetcode.com/problems/balanced-binary-tree/
Pattern: Tree DFS (bottom-up height check)

Prompt:
    A binary tree is height-balanced if, at EVERY node, the heights of the left
    and right subtrees differ by at most 1. Return True if the tree is balanced.
    An empty tree is balanced.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    is_balanced([3, 9, 20, None, None, 15, 7]) -> True
    is_balanced([1, 2, 2, 3, 3, None, None, 4, 4]) -> False
    is_balanced([]) -> True

Constraints:
    - 0 <= number of nodes <= 5000
    - -10^4 <= node value <= 10^4

Target complexity: O(n) time, O(h) space
Hint: Return height from the recursion, and use a sentinel (e.g. -1) to signal 'already unbalanced'.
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


def is_balanced(root: TreeNode | None) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 9, 20, None, None, 15, 7],), True),
        (([1, 2, 2, 3, 3, None, None, 4, 4],), False),
        (([],), True),
        (([1, 2, 2, 3, None, None, 3, 4, None, None, 4],), False),
        (([1, 2, 3, 4],), True),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_balanced(build_tree(args[0]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_balanced{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

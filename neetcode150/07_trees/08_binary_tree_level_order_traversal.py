"""
Binary Tree Level Order Traversal  [Medium]  LeetCode #102
https://leetcode.com/problems/binary-tree-level-order-traversal/
Pattern: BFS (queue, level by level)

Prompt:
    Return the node values grouped by depth: a list of levels from top to
    bottom, each level listing its values left to right. Empty tree -> [].

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    level_order([3, 9, 20, None, None, 15, 7]) -> [[3], [9, 20], [15, 7]]
    level_order([1]) -> [[1]]
    level_order([]) -> []

Constraints:
    - 0 <= number of nodes <= 2000
    - -1000 <= node value <= 1000

Target complexity: O(n) time, O(n) space
Hint: Process the queue one level at a time by snapshotting its length before popping.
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


def level_order(root: TreeNode | None) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 9, 20, None, None, 15, 7],), [[3], [9, 20], [15, 7]]),
        (([1],), [[1]]),
        (([],), []),
        (([1, 2, 3, 4, None, None, 5],), [[1], [2, 3], [4, 5]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = level_order(build_tree(args[0]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  level_order{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

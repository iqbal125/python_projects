"""
Count Good Nodes in Binary Tree  [Medium]  LeetCode #1448
https://leetcode.com/problems/count-good-nodes-in-binary-tree/
Pattern: Tree DFS (carry running max)

Prompt:
    A node X is "good" if no node on the path from the root down to X has a
    value strictly greater than X's value. Return how many good nodes the tree
    has. The root is always good.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    good_nodes([3, 1, 4, 3, None, 1, 5]) -> 4
    good_nodes([3, 3, None, 4, 2]) -> 3
    good_nodes([1]) -> 1

Constraints:
    - 1 <= number of nodes <= 10^5
    - -10^4 <= node value <= 10^4

Target complexity: O(n) time, O(h) space
Hint: Pass the maximum value seen so far on the path down into each recursive call.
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


def good_nodes(root: TreeNode | None) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 1, 4, 3, None, 1, 5],), 4),
        (([3, 3, None, 4, 2],), 3),
        (([1],), 1),
        (([2, None, 4, 10, 8, None, None, 4],), 4),
        (([9, None, 3, 6],), 1),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = good_nodes(build_tree(args[0]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  good_nodes{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

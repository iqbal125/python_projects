"""
Diameter of Binary Tree  [Easy]  LeetCode #543
https://leetcode.com/problems/diameter-of-binary-tree/
Pattern: Tree DFS (height + global best)

Prompt:
    The diameter of a binary tree is the number of EDGES on the longest path
    between any two nodes. The path does not have to go through the root.
    Return the diameter.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    diameter_of_binary_tree([1, 2, 3, 4, 5]) -> 3    # path 4-2-1-3 or 5-2-1-3
    diameter_of_binary_tree([1, 2]) -> 1

Constraints:
    - 1 <= number of nodes <= 10^4
    - -100 <= node value <= 100

Target complexity: O(n) time, O(h) space
Hint: At each node, the longest path bending there is left height + right height; track the max while computing heights.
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


def diameter_of_binary_tree(root: TreeNode | None) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 4, 5],), 3),
        (([1, 2],), 1),
        (([1],), 0),
        (([1, 2, None, 3, 4, 5, None, None, 6],), 4),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = diameter_of_binary_tree(build_tree(args[0]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  diameter_of_binary_tree{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

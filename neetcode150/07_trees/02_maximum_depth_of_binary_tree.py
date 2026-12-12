"""
Maximum Depth of Binary Tree  [Easy]  LeetCode #104
https://leetcode.com/problems/maximum-depth-of-binary-tree/
Pattern: Tree DFS (recursive height)

Prompt:
    Return the number of nodes on the longest path from the root down to any leaf.
    An empty tree has depth 0.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    max_depth([3, 9, 20, None, None, 15, 7]) -> 3
    max_depth([1, None, 2]) -> 2
    max_depth([]) -> 0

Constraints:
    - 0 <= number of nodes <= 10^4
    - -100 <= node value <= 100

Target complexity: O(n) time, O(h) space
Hint: depth(node) = 1 + the larger depth of its two subtrees.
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


def max_depth(root: TreeNode | None) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 9, 20, None, None, 15, 7],), 3),
        (([1, None, 2],), 2),
        (([],), 0),
        (([1],), 1),
        (([1, 2, None, 3, None, 4],), 4),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = max_depth(build_tree(args[0]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  max_depth{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

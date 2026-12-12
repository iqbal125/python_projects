"""
Invert Binary Tree  [Easy]  LeetCode #226
https://leetcode.com/problems/invert-binary-tree/
Pattern: Tree DFS / BFS (swap children)

Prompt:
    Given the root of a binary tree, mirror it: every node's left and right
    children trade places, all the way down. Return the root of the mirrored tree.
    An empty tree stays empty.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    invert_tree([4, 2, 7, 1, 3, 6, 9]) -> [4, 7, 2, 9, 6, 3, 1]
    invert_tree([2, 1, 3]) -> [2, 3, 1]
    invert_tree([]) -> []

Constraints:
    - 0 <= number of nodes <= 100
    - -100 <= node value <= 100

Target complexity: O(n) time, O(h) space
Hint: Swap the two children of the current node, then recurse into both.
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


def invert_tree(root: TreeNode | None) -> TreeNode | None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([4, 2, 7, 1, 3, 6, 9],), [4, 7, 2, 9, 6, 3, 1]),
        (([2, 1, 3],), [2, 3, 1]),
        (([],), []),
        (([1],), [1]),
        (([1, 2],), [1, None, 2]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = tree_to_list(invert_tree(build_tree(args[0])))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  invert_tree{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

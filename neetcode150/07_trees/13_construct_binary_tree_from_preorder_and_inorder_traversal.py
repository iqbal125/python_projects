"""
Construct Binary Tree from Preorder and Inorder Traversal  [Medium]  LeetCode #105
https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
Pattern: Recursion + hash map of inorder indices

Prompt:
    You are given two lists describing the same binary tree: its preorder
    traversal and its inorder traversal. All values are distinct.
    Rebuild the tree and return its root.
    (Named build_tree_from_traversals here because build_tree is the test helper.)

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    build_tree_from_traversals([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]) -> [3, 9, 20, None, None, 15, 7]
    build_tree_from_traversals([-1], [-1]) -> [-1]

Constraints:
    - 1 <= len(preorder) == len(inorder) <= 3000
    - Values are unique; inorder is a permutation of preorder
    - The input always describes a valid tree

Target complexity: O(n) time, O(n) space
Hint: preorder[0] is the root; its position in inorder splits the left and right subtrees.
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


def build_tree_from_traversals(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]), [3, 9, 20, None, None, 15, 7]),
        (([-1], [-1]), [-1]),
        (([1, 2], [2, 1]), [1, 2]),
        (([1, 2], [1, 2]), [1, None, 2]),
        (([1, 2, 4, 5, 3], [4, 2, 5, 1, 3]), [1, 2, 3, 4, 5]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = tree_to_list(build_tree_from_traversals(list(args[0]), list(args[1])))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  build_tree_from_traversals{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

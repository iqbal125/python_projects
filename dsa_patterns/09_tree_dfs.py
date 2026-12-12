"""
Tree DFS

When to use (signals in the problem statement):
    - Binary tree / BST problems: depth, diameter, path sums, balanced, validate BST
    - Answer at a node depends on answers of its children -> return values UP
    - Answer depends on the path from the root -> pass state DOWN as arguments
    - BST: "kth smallest", "sorted order" -> inorder traversal
Core idea:
    Recursion mirrors the tree. Decide per problem:
      (a) what each call RETURNS to its parent (height, sum, (is_ok, info)...)
      (b) what each call RECEIVES from its parent (bounds, running sum, depth...)
      (c) what global/nonlocal answer gets updated along the way
    Iterative versions use an explicit stack.
Complexity: O(n) time, O(h) space (h = height; O(n) worst case for a skewed tree)
Common pitfalls:
    - Python recursion limit (~1000): use iteration or sys.setrecursionlimit for deep trees
    - Confusing "path through node" (diameter) with "path returned to parent" (one branch)
    - Validating BST by only comparing to direct children (need min/max bounds)
Practice (NeetCode 150): Invert Binary Tree, Maximum Depth, Diameter of Binary Tree,
    Balanced Binary Tree, Same Tree, Subtree of Another Tree, Validate BST,
    Kth Smallest in BST, Count Good Nodes, Binary Tree Maximum Path Sum, LCA of BST
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TreeNode:
    val: int = 0
    left: TreeNode | None = None
    right: TreeNode | None = None


def build(values: list[int | None]) -> TreeNode | None:
    """Build from LeetCode-style level order list."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue, i = [root], 1
    for node in queue:                       # list grows while iterating: acts as a queue
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


# ---------------------------------------------------------------------------
# TEMPLATE: recursive DFS (the three orders differ only in WHERE you "visit")
# ---------------------------------------------------------------------------
def dfs_orders(root: TreeNode | None) -> tuple[list[int], list[int], list[int]]:
    pre, ino, post = [], [], []

    def dfs(node: TreeNode | None) -> None:
        if node is None:                    # 1. base case
            return
        pre.append(node.val)                # 2. preorder: before children
        dfs(node.left)
        ino.append(node.val)                # 3. inorder: between children (BST -> sorted)
        dfs(node.right)
        post.append(node.val)               # 4. postorder: after children (bottom-up)

    dfs(root)
    return pre, ino, post


# ---------------------------------------------------------------------------
# Iterative versions (explicit stack)
# ---------------------------------------------------------------------------
def preorder_iterative(root: TreeNode | None) -> list[int]:
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right:                      # push right first so left is processed first
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def inorder_iterative(root: TreeNode | None) -> list[int]:
    out, stack, node = [], [], root
    while stack or node:
        while node:                         # go as far left as possible
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.val)
        node = node.right
    return out


def postorder_iterative(root: TreeNode | None) -> list[int]:
    """Do a root-right-left preorder, then reverse it -> left-right-root."""
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return out[::-1]


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def diameter(root: TreeNode | None) -> int:
    """Return-up pattern: return height, update global best with left+right."""
    best = 0

    def height(node: TreeNode | None) -> int:
        nonlocal best
        if not node:
            return 0
        lh, rh = height(node.left), height(node.right)
        best = max(best, lh + rh)           # path THROUGH this node (edges)
        return 1 + max(lh, rh)              # only one branch goes up to the parent

    height(root)
    return best


def is_balanced(root: TreeNode | None) -> bool:
    """Return -1 as a sentinel for 'unbalanced' to short-circuit."""
    def h(node: TreeNode | None) -> int:
        if not node:
            return 0
        lh, rh = h(node.left), h(node.right)
        if lh < 0 or rh < 0 or abs(lh - rh) > 1:
            return -1
        return 1 + max(lh, rh)
    return h(root) >= 0


def good_nodes(root: TreeNode | None) -> int:
    """Pass-down pattern: carry the max seen on the root->node path."""
    def dfs(node: TreeNode | None, path_max: int) -> int:
        if not node:
            return 0
        good = 1 if node.val >= path_max else 0
        path_max = max(path_max, node.val)
        return good + dfs(node.left, path_max) + dfs(node.right, path_max)
    return dfs(root, float("-inf"))


def is_valid_bst(root: TreeNode | None) -> bool:
    """BST property: every node in (low, high) bounds inherited from ancestors."""
    def valid(node: TreeNode | None, low: float, high: float) -> bool:
        if not node:
            return True
        if not low < node.val < high:
            return False
        return valid(node.left, low, node.val) and valid(node.right, node.val, high)
    return valid(root, float("-inf"), float("inf"))


def kth_smallest(root: TreeNode | None, k: int) -> int:
    """Inorder of a BST is sorted; stop at the kth visit."""
    stack, node = [], root
    while True:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right


if __name__ == "__main__":
    t = build([4, 2, 6, 1, 3, 5, 7])
    pre, ino, post = dfs_orders(t)
    assert pre == [4, 2, 1, 3, 6, 5, 7] == preorder_iterative(t)
    assert ino == [1, 2, 3, 4, 5, 6, 7] == inorder_iterative(t)
    assert post == [1, 3, 2, 5, 7, 6, 4] == postorder_iterative(t)
    assert diameter(build([1, 2, 3, 4, 5])) == 3
    assert is_balanced(build([3, 9, 20, None, None, 15, 7]))
    assert not is_balanced(build([1, 2, 2, 3, 3, None, None, 4, 4]))
    assert good_nodes(build([3, 1, 4, 3, None, 1, 5])) == 4
    assert is_valid_bst(t)
    assert not is_valid_bst(build([5, 1, 4, None, None, 3, 6]))
    assert not is_valid_bst(build([5, 4, 6, None, None, 3, 7]))   # 3 < 5 in right subtree
    assert kth_smallest(t, 3) == 3
    print("09_tree_dfs.py: all examples passed")

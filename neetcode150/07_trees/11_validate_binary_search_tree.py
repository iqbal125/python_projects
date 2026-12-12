"""
Validate Binary Search Tree  [Medium]  LeetCode #98
https://leetcode.com/problems/validate-binary-search-tree/
Pattern: Tree DFS (min/max bounds)

Prompt:
    Return True if the tree is a valid binary search tree:
      - every value in a node's left subtree is STRICTLY less than the node's value,
      - every value in its right subtree is STRICTLY greater,
      - and both subtrees are themselves valid BSTs.
    Duplicates are therefore not allowed.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    is_valid_bst([2, 1, 3]) -> True
    is_valid_bst([5, 1, 4, None, None, 3, 6]) -> False   # 4 is in 5's right subtree
    is_valid_bst([5, 4, 6, None, None, 3, 7]) -> False   # 3 is in 5's right subtree

Constraints:
    - 1 <= number of nodes <= 10^4
    - -2^31 <= node value <= 2^31 - 1

Target complexity: O(n) time, O(h) space
Hint: Checking only parent/child is not enough: pass down an allowed (low, high) range.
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


def is_valid_bst(root: TreeNode | None) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 1, 3],), True),
        (([5, 1, 4, None, None, 3, 6],), False),
        (([5, 4, 6, None, None, 3, 7],), False),
        (([2, 2, 2],), False),
        (([1],), True),
        (([2147483647],), True),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_valid_bst(build_tree(args[0]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_valid_bst{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

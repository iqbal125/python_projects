"""
Same Tree  [Easy]  LeetCode #100
https://leetcode.com/problems/same-tree/
Pattern: Tree DFS (parallel traversal)

Prompt:
    Given the roots of two binary trees p and q, return True if they are
    identical: same shape and the same value at every corresponding node.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    is_same_tree([1, 2, 3], [1, 2, 3]) -> True
    is_same_tree([1, 2], [1, None, 2]) -> False
    is_same_tree([1, 2, 1], [1, 1, 2]) -> False

Constraints:
    - 0 <= number of nodes in each tree <= 100
    - -10^4 <= node value <= 10^4

Target complexity: O(n) time, O(h) space
Hint: Handle the both-None and one-None cases first, then compare values and recurse.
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


def is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3], [1, 2, 3]), True),
        (([1, 2], [1, None, 2]), False),
        (([1, 2, 1], [1, 1, 2]), False),
        (([], []), True),
        (([1], []), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_same_tree(build_tree(args[0]), build_tree(args[1]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_same_tree{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

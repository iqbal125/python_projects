"""
Binary Tree Right Side View  [Medium]  LeetCode #199
https://leetcode.com/problems/binary-tree-right-side-view/
Pattern: BFS (last node per level)

Prompt:
    Picture yourself standing to the right of the tree. Return the values you
    can see, from top to bottom: the rightmost node of each level.
    (That node may sit in the LEFT subtree if the right side is shorter.)

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    right_side_view([1, 2, 3, None, 5, None, 4]) -> [1, 3, 4]
    right_side_view([1, 2, 3, 4]) -> [1, 3, 4]
    right_side_view([]) -> []

Constraints:
    - 0 <= number of nodes <= 100
    - -100 <= node value <= 100

Target complexity: O(n) time, O(n) space
Hint: Level-order traversal; keep only the last node of every level.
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


def right_side_view(root: TreeNode | None) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, None, 5, None, 4],), [1, 3, 4]),
        (([1, None, 3],), [1, 3]),
        (([],), []),
        (([1, 2, 3, 4],), [1, 3, 4]),
        (([1, 2, 3, None, 5],), [1, 3, 5]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = right_side_view(build_tree(args[0]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  right_side_view{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

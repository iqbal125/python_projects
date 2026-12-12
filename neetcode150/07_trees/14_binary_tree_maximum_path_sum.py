"""
Binary Tree Maximum Path Sum  [Hard]  LeetCode #124
https://leetcode.com/problems/binary-tree-maximum-path-sum/
Pattern: Tree DFS (best downward gain + global best)

Prompt:
    A path is any sequence of nodes where each adjacent pair is connected by an
    edge, and no node appears twice. It needs at least one node and need not pass
    through the root. A path's sum is the total of its node values.
    Return the largest possible path sum in the tree. Values may be negative.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    max_path_sum([1, 2, 3]) -> 6                          # 2 -> 1 -> 3
    max_path_sum([-10, 9, 20, None, None, 15, 7]) -> 42   # 15 -> 20 -> 7
    max_path_sum([-3]) -> -3

Constraints:
    - 1 <= number of nodes <= 3 * 10^4
    - -1000 <= node value <= 1000

Target complexity: O(n) time, O(h) space
Hint: Return the best single-branch gain upward (clamp negatives to 0), but update the answer with left + node + right.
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


def max_path_sum(root: TreeNode | None) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3],), 6),
        (([-10, 9, 20, None, None, 15, 7],), 42),
        (([-3],), -3),
        (([2, -1],), 2),
        (([-2, -1],), -1),
        (([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1],), 48),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = max_path_sum(build_tree(args[0]))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  max_path_sum{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

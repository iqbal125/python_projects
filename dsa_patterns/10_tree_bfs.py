"""
Tree BFS (level-order traversal)

When to use (signals in the problem statement):
    - "Level by level", "level order", "zigzag", "average of each level"
    - "Right side view", "left view", "largest value in each row"
    - "Minimum depth" / closest leaf (BFS stops at the first leaf found)
    - Serialize / deserialize a tree
Core idea:
    Use a deque. At the start of each level, len(queue) is exactly the number of
    nodes on that level -> process that many, enqueuing their children for the next.
Complexity: O(n) time, O(w) space (w = max width, up to n/2)
Common pitfalls:
    - Using list.pop(0) (O(n)) instead of deque.popleft() (O(1))
    - Reading len(queue) inside the loop instead of snapshotting it per level
    - Forgetting the empty-tree case
Practice (NeetCode 150): Binary Tree Level Order Traversal, Binary Tree Right Side View,
    Count Good Nodes (also DFS), Serialize and Deserialize Binary Tree;
    (related) Zigzag Level Order, Minimum Depth
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass


@dataclass
class TreeNode:
    val: int = 0
    left: TreeNode | None = None
    right: TreeNode | None = None


def build(values: list[int | None]) -> TreeNode | None:
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue, i = deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i]); queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i]); queue.append(node.right)
        i += 1
    return root


# ---------------------------------------------------------------------------
# TEMPLATE: level order
# ---------------------------------------------------------------------------
def level_order(root: TreeNode | None) -> list[list[int]]:
    if not root:                            # 1. empty tree
        return []
    levels: list[list[int]] = []
    queue = deque([root])                   # 2. seed with the root
    while queue:
        level: list[int] = []
        for _ in range(len(queue)):         # 3. snapshot: exactly this level's nodes
            node = queue.popleft()
            level.append(node.val)          # 4. process the node
            if node.left:                   # 5. enqueue the next level
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)                # 6. level finished
    return levels


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def right_side_view(root: TreeNode | None) -> list[int]:
    """Last node of each level."""
    return [level[-1] for level in level_order(root)]


def zigzag_level_order(root: TreeNode | None) -> list[list[int]]:
    """Alternate direction: reverse every other level (or appendleft into a deque)."""
    result = []
    for depth, level in enumerate(level_order(root)):
        result.append(level if depth % 2 == 0 else level[::-1])
    return result


def min_depth(root: TreeNode | None) -> int:
    """BFS returns at the FIRST leaf -> no need to explore deeper levels."""
    if not root:
        return 0
    queue = deque([(root, 1)])              # carry depth alongside the node
    while queue:
        node, depth = queue.popleft()
        if not node.left and not node.right:
            return depth
        for child in (node.left, node.right):
            if child:
                queue.append((child, depth + 1))
    return 0


def level_averages(root: TreeNode | None) -> list[float]:
    return [sum(level) / len(level) for level in level_order(root)]


if __name__ == "__main__":
    t = build([3, 9, 20, None, None, 15, 7])
    assert level_order(t) == [[3], [9, 20], [15, 7]]
    assert level_order(None) == []
    assert right_side_view(build([1, 2, 3, None, 5, None, 4])) == [1, 3, 4]
    assert right_side_view(build([1, 2, 3, 4])) == [1, 3, 4]
    assert zigzag_level_order(t) == [[3], [20, 9], [15, 7]]
    assert min_depth(t) == 2
    assert min_depth(build([2, None, 3, None, 4, None, 5, None, 6])) == 5
    assert level_averages(t) == [3.0, 14.5, 11.0]
    print("10_tree_bfs.py: all examples passed")

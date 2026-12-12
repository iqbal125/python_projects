"""
Serialize and Deserialize Binary Tree  [Hard]  LeetCode #297
https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
Pattern: Preorder DFS with null markers (or BFS)

Prompt:
    Design two functions:
      - serialize(root) turns a binary tree into a string (any format you like),
      - deserialize(data) turns that string back into the exact same tree.
    The only requirement is that deserialize(serialize(root)) reproduces the
    original tree (structure and values). Values can be negative or multi-digit.

Examples:
    (trees are written in LeetCode level-order list form; None = missing child)
    tree_to_list(deserialize(serialize(build_tree([1, 2, 3, None, None, 4, 5])))) -> [1, 2, 3, None, None, 4, 5]
    tree_to_list(deserialize(serialize(build_tree([])))) -> []

Constraints:
    - 0 <= number of nodes <= 10^4
    - -1000 <= node value <= 1000
    - serialize must return a str

Target complexity: O(n) time, O(n) space for both functions
Hint: Write values in preorder with a marker like 'N' for missing children; read them back with an iterator.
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


def serialize(root: TreeNode | None) -> str:
    pass


def deserialize(data: str) -> TreeNode | None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, None, None, 4, 5],), [1, 2, 3, None, None, 4, 5]),
        (([],), []),
        (([1],), [1]),
        (([1, None, 2, None, 3],), [1, None, 2, None, 3]),
        (([-1, 0, 1000, None, -50],), [-1, 0, 1000, None, -50]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            data = serialize(build_tree(args[0]))
            got = tree_to_list(deserialize(data))
            ok = isinstance(data, str) and got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  roundtrip{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

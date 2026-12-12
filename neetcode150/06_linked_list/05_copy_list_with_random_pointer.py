"""
Copy List with Random Pointer  [Medium]  LeetCode #138
https://leetcode.com/problems/copy-list-with-random-pointer/
Pattern: Hash map from original node to its copy

Prompt:
    Each node in this linked list has a `next` pointer and a `random` pointer that may
    point to any node of the list or be None. Return a deep copy: completely new nodes
    with the same values, whose `next` and `random` pointers point at the matching new
    nodes. No pointer in the copy may refer to a node of the original list, and the
    original must be left unchanged.

    Tests describe a list as [[val, random_index], ...], where random_index is the
    position of the node that `random` points to (None if it points nowhere).

Examples:
    copy_random_list([[7, None], [13, 0], [11, 4], [10, 2], [1, 0]])
        -> a brand-new list with the same shape: [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
    copy_random_list([]) -> None

Constraints:
    - 0 <= number of nodes <= 1000
    - -10^4 <= node.val <= 10^4
    - random is None or points to a node in the list

Target complexity: O(n) time, O(n) space (O(1) extra is possible by interleaving copies)
Hint: Pass 1: make a copy of every node. Pass 2: wire next/random through an old -> new map.
"""


class Node:
    def __init__(self, val: int, next: "Node | None" = None, random: "Node | None" = None):
        self.val = val
        self.next = next
        self.random = random


def build_random_list(pairs: list[list[int | None]]) -> Node | None:
    nodes = [Node(val) for val, _ in pairs]
    for i, (_, rand) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        nodes[i].random = None if rand is None else nodes[rand]
    return nodes[0] if nodes else None


def collect_nodes(head: Node | None, limit: int = 10_000) -> list[Node]:
    nodes = []
    while head is not None:
        nodes.append(head)
        head = head.next
        if len(nodes) > limit:
            raise ValueError("list too long - did you create a cycle?")
    return nodes


def to_pairs(head: Node | None) -> list[list[int | None]]:
    nodes = collect_nodes(head)
    index = {id(n): i for i, n in enumerate(nodes)}
    out = []
    for n in nodes:
        if n.random is not None and id(n.random) not in index:
            raise ValueError(f"random pointer of node {n.val} points outside the list")
        out.append([n.val, None if n.random is None else index[id(n.random)]])
    return out


def copy_random_list(head: Node | None) -> Node | None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]],
        [[1, 1], [2, 1]],
        [[3, None], [3, 0], [3, None]],
        [[5, 0]],
        [],
    ]
    passed = 0
    for pairs in cases:
        try:
            head = build_random_list(pairs)
            original_ids = {id(n) for n in collect_nodes(head)}
            copy = copy_random_list(head)
            got = to_pairs(copy)
            shared = any(id(n) in original_ids for n in collect_nodes(copy))
            untouched = to_pairs(head) == pairs
            ok = got == pairs and not shared and untouched
            if shared:
                got = f"{got!r} (but shares nodes with the original - not a deep copy)"
            elif not untouched:
                got = f"{got!r} (but the original list was modified)"
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  copy_random_list({pairs!r}) -> {got!s}  (expected {pairs!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

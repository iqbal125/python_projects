"""
Clone Graph  [Medium]  LeetCode #133
https://leetcode.com/problems/clone-graph/
Pattern: DFS / BFS with old -> new hash map

Prompt:
    You get a reference to one node of a connected, undirected graph. Each Node
    has an int val and a list of neighbors. Return a DEEP COPY of the whole
    graph: brand-new Node objects with the same values and the same connections;
    no node of the copy may be an original node. If the input is None return None.
    In the tests, graphs are written as adjacency lists: node values are 1..n,
    adj[i] lists the neighbor values of node i + 1, and the given node is node 1.

Examples:
    clone_graph(<graph [[2, 4], [1, 3], [2, 4], [1, 3]]>) -> copy with adjacency [[2, 4], [1, 3], [2, 4], [1, 3]]
    clone_graph(<graph [[]]>) -> copy of a single node with no neighbors
    clone_graph(None) -> None

Constraints:
    - 0 <= number of nodes <= 100
    - Node values are unique, 1..n; no repeated edges or self-loops
    - The graph is connected

Target complexity: O(V + E) time, O(V) space
Hint: Map each original node to its clone; create the clone the first time you see a node.
"""

from __future__ import annotations


class Node:
    def __init__(self, val: int = 0, neighbors: list[Node] | None = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def build_graph(adj: list[list[int]]) -> Node | None:
    """Build a graph from an adjacency list (node i + 1 has neighbors adj[i]); returns node 1."""
    if not adj:
        return None
    nodes = [Node(i + 1) for i in range(len(adj))]
    for i, nbrs in enumerate(adj):
        nodes[i].neighbors = [nodes[v - 1] for v in nbrs]
    return nodes[0]


def graph_to_adj(node: Node | None) -> list[list[int]]:
    """Inverse of build_graph: collect all reachable nodes, return adjacency by value."""
    if node is None:
        return []
    seen = {id(node): node}
    stack = [node]
    while stack:
        cur = stack.pop()
        for nb in cur.neighbors:
            if id(nb) not in seen:
                seen[id(nb)] = nb
                stack.append(nb)
    ordered = sorted(seen.values(), key=lambda n: n.val)
    return [[nb.val for nb in n.neighbors] for n in ordered]


def clone_graph(node: Node | None) -> Node | None:
    pass


# ---------------------------------------------------------------- tests
def _node_ids(node: Node | None) -> set[int]:
    if node is None:
        return set()
    seen = {id(node)}
    stack = [node]
    while stack:
        for nb in stack.pop().neighbors:
            if id(nb) not in seen:
                seen.add(id(nb))
                stack.append(nb)
    return seen


def run_tests() -> bool:
    cases = [
        (([[2, 4], [1, 3], [2, 4], [1, 3]],), [[2, 4], [1, 3], [2, 4], [1, 3]]),
        (([[]],), [[]]),
        (([],), []),
        (([[2], [1]],), [[2], [1]]),
        (([[2, 3], [1, 3], [1, 2]],), [[2, 3], [1, 3], [1, 2]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            original = build_graph(args[0])
            cloned = clone_graph(original)
            got = graph_to_adj(cloned)
            shares_nodes = bool(_node_ids(original) & _node_ids(cloned))
            unchanged = graph_to_adj(original) == args[0]
            ok = got == expected and not shares_nodes and unchanged
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  clone_graph{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

"""
Topological Sort

When to use (signals in the problem statement):
    - "Prerequisites", "dependencies", "must happen before", "build order"
    - Directed graph: "is there a valid ordering?", "can all courses be finished?"
    - Detect a cycle in a DIRECTED graph
    - Derive an order from pairwise constraints (Alien Dictionary)
Core idea:
    Kahn's (BFS): repeatedly take nodes with in-degree 0, remove their outgoing
    edges. If you output fewer than n nodes, a cycle exists.
    DFS: a node is appended AFTER all its descendants finish (postorder); reverse the
    postorder for the topological order. Three colors detect back edges (cycles):
    WHITE = unvisited, GRAY = on current recursion path, BLACK = done.
Complexity: O(V + E) time and space
Common pitfalls:
    - Edge direction: [course, prereq] means prereq -> course
    - Using a plain visited set for DFS cycle detection (need the GRAY state)
    - Forgetting isolated nodes (start Kahn's with ALL in-degree-0 nodes)
Practice (NeetCode 150): Course Schedule, Course Schedule II, Alien Dictionary
"""
from collections import deque

WHITE, GRAY, BLACK = 0, 1, 2


# ---------------------------------------------------------------------------
# TEMPLATE 1: Kahn's algorithm (BFS on in-degrees)
# ---------------------------------------------------------------------------
def kahn_topo_sort(n: int, edges: list[tuple[int, int]]) -> list[int]:
    """edges are (u, v) meaning u must come before v. Returns [] if there is a cycle."""
    graph: list[list[int]] = [[] for _ in range(n)]
    indegree = [0] * n
    for u, v in edges:                        # 1. build graph + in-degrees
        graph[u].append(v)
        indegree[v] += 1
    queue = deque(i for i in range(n) if indegree[i] == 0)   # 2. all sources
    order: list[int] = []
    while queue:
        node = queue.popleft()
        order.append(node)                    # 3. node has no remaining prerequisites
        for nei in graph[node]:
            indegree[nei] -= 1                # 4. "remove" the edge node -> nei
            if indegree[nei] == 0:
                queue.append(nei)
    return order if len(order) == n else []   # 5. leftovers are stuck in a cycle


# ---------------------------------------------------------------------------
# TEMPLATE 2: DFS with colors
# ---------------------------------------------------------------------------
def dfs_topo_sort(n: int, edges: list[tuple[int, int]]) -> list[int]:
    graph: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
    color = [WHITE] * n
    postorder: list[int] = []

    def dfs(node: int) -> bool:               # returns False if a cycle is found
        color[node] = GRAY                    # on the current path
        for nei in graph[node]:
            if color[nei] == GRAY:            # back edge -> cycle
                return False
            if color[nei] == WHITE and not dfs(nei):
                return False
        color[node] = BLACK                   # fully explored
        postorder.append(node)                # all descendants already appended
        return True

    for node in range(n):
        if color[node] == WHITE and not dfs(node):
            return []
    return postorder[::-1]


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    """Course Schedule: [a, b] means take b before a -> edge b -> a."""
    return len(kahn_topo_sort(num_courses, [(b, a) for a, b in prerequisites])) == num_courses


def alien_order(words: list[str]) -> str:
    """Alien Dictionary: first differing char of adjacent words gives an edge."""
    chars = sorted({c for w in words for c in w})
    index = {c: i for i, c in enumerate(chars)}
    edges: set[tuple[int, int]] = set()
    for w1, w2 in zip(words, words[1:]):
        for a, b in zip(w1, w2):
            if a != b:
                edges.add((index[a], index[b]))
                break
        else:                                  # no difference found
            if len(w1) > len(w2):              # "abc" before "ab" is invalid
                return ""
    order = kahn_topo_sort(len(chars), sorted(edges))
    return "".join(chars[i] for i in order)


def is_valid_order(n: int, edges: list[tuple[int, int]], order: list[int]) -> bool:
    pos = {node: i for i, node in enumerate(order)}
    return len(order) == n and all(pos[u] < pos[v] for u, v in edges)


if __name__ == "__main__":
    edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
    assert is_valid_order(6, edges, kahn_topo_sort(6, edges))
    assert is_valid_order(6, edges, dfs_topo_sort(6, edges))
    cyclic = [(0, 1), (1, 2), (2, 0)]
    assert kahn_topo_sort(3, cyclic) == [] and dfs_topo_sort(3, cyclic) == []
    assert can_finish(2, [[1, 0]])
    assert not can_finish(2, [[1, 0], [0, 1]])
    assert alien_order(["wrt", "wrf", "er", "ett", "rftt"]) == "wertf"
    assert alien_order(["abc", "ab"]) == ""
    assert alien_order(["z", "x", "z"]) == ""
    print("12_topological_sort.py: all examples passed")

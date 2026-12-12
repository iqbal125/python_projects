"""
Minimum Spanning Tree (Prim, Kruskal)

When to use (signals in the problem statement):
    - "Connect all points / cities / nodes with minimum total cost"
    - Undirected, weighted, and every node must end up connected
    - Note: MST minimizes TOTAL edge weight, not the path between two nodes
      (that's shortest paths)
Core idea:
    Kruskal: sort edges by weight; add each edge if it joins two different
    components (union-find). Stop after n-1 edges. Best for sparse edge lists.
    Prim: grow a tree from any node; repeatedly add the cheapest edge leaving the
    tree (min-heap). Best for dense graphs / implicit complete graphs.
    Both are greedy and correct by the "cut property": the lightest edge crossing
    any cut belongs to some MST.
Complexity: Kruskal O(E log E); Prim with heap O(E log V); Prim O(V^2) for dense arrays
Common pitfalls:
    - Graph may be disconnected -> check that n-1 edges were used
    - Prim: skip nodes already in the tree when popped (lazy deletion)
    - Using MST for a directed graph (needs a different algorithm)
Practice (NeetCode 150): Min Cost to Connect All Points
"""
import heapq


class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


# ---------------------------------------------------------------------------
# TEMPLATE 1: Kruskal
# ---------------------------------------------------------------------------
def kruskal(n: int, edges: list[tuple[int, int, int]]) -> int:
    """edges: (u, v, w). Returns total MST weight, or -1 if disconnected."""
    dsu = DSU(n)
    total = used = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):   # 1. cheapest edges first
        if dsu.union(u, v):                   # 2. only if it connects two components
            total += w
            used += 1
            if used == n - 1:                 # 3. a spanning tree has n-1 edges
                break
    return total if used == n - 1 else -1


# ---------------------------------------------------------------------------
# TEMPLATE 2: Prim (heap)
# ---------------------------------------------------------------------------
def prim(n: int, edges: list[tuple[int, int, int]]) -> int:
    graph: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((w, v))
        graph[v].append((w, u))               # undirected
    in_tree = [False] * n
    heap = [(0, 0)]                           # 1. (cost to attach, node); start at node 0
    total = count = 0
    while heap and count < n:
        w, node = heapq.heappop(heap)         # 2. cheapest edge leaving the tree
        if in_tree[node]:                     # 3. stale: node already attached
            continue
        in_tree[node] = True
        total += w
        count += 1
        for nw, nei in graph[node]:           # 4. new frontier edges
            if not in_tree[nei]:
                heapq.heappush(heap, (nw, nei))
    return total if count == n else -1


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def manhattan(p: list[int], q: list[int]) -> int:
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def min_cost_connect_points_prim(points: list[list[int]]) -> int:
    """Complete graph: O(n^2) array-based Prim avoids building n^2 edges."""
    n = len(points)
    best = [float("inf")] * n                 # cheapest edge from tree to each node
    best[0] = 0
    in_tree = [False] * n
    total = 0
    for _ in range(n):
        u = min((i for i in range(n) if not in_tree[i]), key=best.__getitem__)
        in_tree[u] = True
        total += best[u]
        for v in range(n):
            if not in_tree[v]:
                best[v] = min(best[v], manhattan(points[u], points[v]))
    return int(total)


def min_cost_connect_points_kruskal(points: list[list[int]]) -> int:
    n = len(points)
    edges = [(i, j, manhattan(points[i], points[j]))
             for i in range(n) for j in range(i + 1, n)]
    return kruskal(n, edges)


if __name__ == "__main__":
    edges = [(0, 1, 4), (0, 2, 3), (1, 2, 1), (1, 3, 2), (2, 3, 4), (3, 4, 2), (4, 5, 6)]
    assert kruskal(6, edges) == prim(6, edges) == 14
    assert kruskal(3, [(0, 1, 1)]) == prim(3, [(0, 1, 1)]) == -1   # disconnected
    pts = [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]
    assert min_cost_connect_points_prim(pts) == min_cost_connect_points_kruskal(pts) == 20
    assert min_cost_connect_points_prim([[3, 12], [-2, 5], [-4, 1]]) == 18
    print("15_minimum_spanning_tree.py: all examples passed")

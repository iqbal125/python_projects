"""
Shortest Paths (weighted graphs)

When to use (signals in the problem statement):
    - "Minimum cost / time / effort" to reach a node, edges have WEIGHTS
    - Non-negative weights -> Dijkstra
    - Negative weights, or "at most K edges / stops" -> Bellman-Ford
    - Weights are only 0 or 1 -> 0-1 BFS with a deque
    - Unweighted -> plain BFS (see 11_graph_traversal.py)
Core idea:
    Dijkstra: a min-heap of (distance, node). Pop the closest unfinished node; its
    distance is final (non-negative weights guarantee nothing later is shorter).
    Relax its edges and push improved distances ("lazy deletion": skip stale entries).
    Bellman-Ford: relax EVERY edge k times; after round i, dist holds the best path
    using at most i edges. Copy dist each round when edges are limited.
Complexity: Dijkstra O((V + E) log V); Bellman-Ford O(V * E) (or O(K * E));
    0-1 BFS O(V + E)
Common pitfalls:
    - Dijkstra with negative edges gives wrong answers
    - Not skipping stale heap entries (`if d > dist[node]: continue`) -> slow
    - Bellman-Ford with K stops: relax from a COPY of the previous round, otherwise
      one round can chain several edges
Practice (NeetCode 150): Network Delay Time, Cheapest Flights Within K Stops,
    Swim in Rising Water, Path With Minimum Effort (related)
"""
import heapq
from collections import deque

INF = float("inf")


# ---------------------------------------------------------------------------
# TEMPLATE: Dijkstra
# ---------------------------------------------------------------------------
def dijkstra(n: int, edges: list[tuple[int, int, int]], source: int) -> list[float]:
    graph: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for u, v, w in edges:                     # 1. adjacency list of (neighbor, weight)
        graph[u].append((v, w))
    dist = [INF] * n
    dist[source] = 0
    heap = [(0, source)]                      # 2. (distance, node): heap orders by distance
    while heap:
        d, node = heapq.heappop(heap)         # 3. closest unfinished node
        if d > dist[node]:                    # 4. stale entry -> skip
            continue
        for nei, w in graph[node]:
            nd = d + w
            if nd < dist[nei]:                # 5. relax: found a shorter path
                dist[nei] = nd
                heapq.heappush(heap, (nd, nei))
    return dist


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def network_delay_time(times: list[list[int]], n: int, k: int) -> int:
    """Time for a signal from k to reach all nodes (1-indexed)."""
    dist = dijkstra(n + 1, [tuple(t) for t in times], k)[1:]
    worst = max(dist)
    return -1 if worst == INF else int(worst)


def cheapest_flights_k_stops(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
    """Bellman-Ford limited to k+1 edges."""
    prices = [INF] * n
    prices[src] = 0
    for _ in range(k + 1):                    # k stops = k + 1 edges
        nxt = prices.copy()                   # relax from LAST round only
        for u, v, w in flights:
            if prices[u] + w < nxt[v]:
                nxt[v] = prices[u] + w
        prices = nxt
    return -1 if prices[dst] == INF else int(prices[dst])


def swim_in_water(grid: list[list[int]]) -> int:
    """Dijkstra variant: path cost = max cell on the path (minimax), not sum."""
    n = len(grid)
    heap = [(grid[0][0], 0, 0)]
    seen = {(0, 0)}
    while heap:
        t, r, c = heapq.heappop(heap)
        if (r, c) == (n - 1, n - 1):
            return t
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen:
                seen.add((nr, nc))
                heapq.heappush(heap, (max(t, grid[nr][nc]), nr, nc))
    return -1


def zero_one_bfs(n: int, edges: list[tuple[int, int, int]], source: int) -> list[float]:
    """Weights in {0, 1}: push 0-edges to the FRONT, 1-edges to the BACK of a deque."""
    graph: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [INF] * n
    dist[source] = 0
    dq = deque([source])
    while dq:
        node = dq.popleft()
        for nei, w in graph[node]:
            if dist[node] + w < dist[nei]:
                dist[nei] = dist[node] + w
                if w == 0:
                    dq.appendleft(nei)        # same distance -> process first
                else:
                    dq.append(nei)
    return dist


if __name__ == "__main__":
    edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
    assert dijkstra(4, edges, 0) == [0, 3, 1, 4]
    assert network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) == 2
    assert network_delay_time([[1, 2, 1]], 2, 2) == -1
    flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    assert cheapest_flights_k_stops(4, flights, 0, 3, 1) == 700
    assert cheapest_flights_k_stops(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0) == 500
    assert swim_in_water([[0, 2], [1, 3]]) == 3
    assert swim_in_water([[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16],
                          [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]]) == 16
    zo = [(0, 1, 1), (0, 2, 0), (2, 1, 0), (1, 3, 1), (2, 3, 1)]
    assert zero_one_bfs(4, zo, 0) == dijkstra(4, zo, 0) == [0, 0, 0, 1]
    print("14_shortest_paths.py: all examples passed")

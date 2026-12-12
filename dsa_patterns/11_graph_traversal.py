"""
Graph Traversal (BFS / DFS)

When to use (signals in the problem statement):
    - Explicit graph: edges list, adjacency list, "n nodes labeled 0..n-1"
    - Implicit graph: grid of cells ("islands", "rotting oranges"), word ladder states
    - "Connected components", "can you reach", "number of islands"
    - "Shortest path / minimum steps" with UNWEIGHTED edges -> BFS
    - "Distance from the nearest X" for every cell -> multi-source BFS
Core idea:
    Build an adjacency list, then explore from a start node, marking nodes visited
    so each is processed once. BFS (queue) explores in order of distance, so the
    first time it reaches a node is via a shortest path. DFS (stack/recursion)
    goes deep first and is simpler for components / reachability.
Complexity: O(V + E) time, O(V) space; grids O(R * C)
Common pitfalls:
    - Mark visited when ENQUEUING (not when dequeuing), or nodes get enqueued many times
    - Undirected edges must be added in both directions
    - Grid bounds checks; mutating the input grid as "visited" (ask if allowed)
    - Recursive DFS on large grids hits the recursion limit -> use an explicit stack
Practice (NeetCode 150): Number of Islands, Max Area of Island, Clone Graph,
    Walls and Gates, Rotting Oranges, Pacific Atlantic Water Flow, Surrounded Regions,
    Word Ladder, Graph Valid Tree
"""
from collections import defaultdict, deque

DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]   # down, up, right, left


def build_adjacency(n: int, edges: list[list[int]], directed: bool = False) -> list[list[int]]:
    graph: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)                # undirected: both directions
    return graph


# ---------------------------------------------------------------------------
# TEMPLATE 1: BFS shortest path (unweighted)
# ---------------------------------------------------------------------------
def bfs_distances(graph: list[list[int]], start: int) -> list[int]:
    dist = [-1] * len(graph)                  # 1. -1 doubles as "not visited"
    dist[start] = 0
    queue = deque([start])                    # 2. seed the queue
    while queue:
        node = queue.popleft()
        for nei in graph[node]:               # 3. explore neighbors
            if dist[nei] == -1:               # 4. first visit = shortest distance
                dist[nei] = dist[node] + 1    # 5. mark visited WHEN ENQUEUING
                queue.append(nei)
    return dist


# ---------------------------------------------------------------------------
# TEMPLATE 2: DFS (recursive and iterative)
# ---------------------------------------------------------------------------
def dfs_recursive(graph: list[list[int]], start: int) -> set[int]:
    visited: set[int] = set()

    def dfs(node: int) -> None:
        visited.add(node)                     # mark on entry
        for nei in graph[node]:
            if nei not in visited:
                dfs(nei)

    dfs(start)
    return visited


def dfs_iterative(graph: list[list[int]], start: int) -> set[int]:
    visited = {start}
    stack = [start]
    while stack:
        node = stack.pop()
        for nei in graph[node]:
            if nei not in visited:
                visited.add(nei)
                stack.append(nei)
    return visited


def count_components(n: int, edges: list[list[int]]) -> int:
    graph = build_adjacency(n, edges)
    visited: set[int] = set()
    components = 0
    for node in range(n):                     # start a new traversal from every unvisited node
        if node not in visited:
            components += 1
            visited |= dfs_iterative(graph, node)
    return components


# ---------------------------------------------------------------------------
# Grid applications
# ---------------------------------------------------------------------------
def num_islands(grid: list[list[str]]) -> int:
    rows, cols = len(grid), len(grid[0])
    seen: set[tuple[int, int]] = set()
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                islands += 1
                stack = [(r, c)]
                seen.add((r, c))
                while stack:
                    cr, cc = stack.pop()
                    for dr, dc in DIRECTIONS:
                        nr, nc = cr + dr, cc + dc
                        if (0 <= nr < rows and 0 <= nc < cols
                                and grid[nr][nc] == "1" and (nr, nc) not in seen):
                            seen.add((nr, nc))
                            stack.append((nr, nc))
    return islands


def oranges_rotting(grid: list[list[int]]) -> int:
    """Multi-source BFS: all rotten oranges start in the queue at time 0."""
    rows, cols = len(grid), len(grid[0])
    queue: deque[tuple[int, int]] = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while queue and fresh:
        for _ in range(len(queue)):           # one BFS level = one minute
            r, c = queue.popleft()
            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2          # mutate grid as the visited marker
                    fresh -= 1
                    queue.append((nr, nc))
        minutes += 1
    return minutes if fresh == 0 else -1


def word_ladder_length(begin: str, end: str, words: list[str]) -> int:
    """Implicit graph BFS: neighbors share a wildcard pattern like 'h*t'."""
    if end not in words:
        return 0
    patterns: defaultdict[str, list[str]] = defaultdict(list)
    for w in words + [begin]:
        for i in range(len(w)):
            patterns[w[:i] + "*" + w[i + 1:]].append(w)
    visited = {begin}
    queue = deque([(begin, 1)])
    while queue:
        word, steps = queue.popleft()
        if word == end:
            return steps
        for i in range(len(word)):
            for nei in patterns[word[:i] + "*" + word[i + 1:]]:
                if nei not in visited:
                    visited.add(nei)
                    queue.append((nei, steps + 1))
    return 0


if __name__ == "__main__":
    g = build_adjacency(6, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]])
    assert bfs_distances(g, 0) == [0, 1, 1, 2, 3, -1]
    assert dfs_recursive(g, 0) == dfs_iterative(g, 0) == {0, 1, 2, 3, 4}
    assert count_components(5, [[0, 1], [1, 2], [3, 4]]) == 2
    grid = [list("11000"), list("11000"), list("00100"), list("00011")]
    assert num_islands(grid) == 3
    assert oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
    assert oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1
    assert word_ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5
    print("11_graph_traversal.py: all examples passed")

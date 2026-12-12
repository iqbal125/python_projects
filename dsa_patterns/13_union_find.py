"""
Union-Find (Disjoint Set Union)

When to use (signals in the problem statement):
    - "Connected components" when edges arrive one at a time (dynamic connectivity)
    - "Are x and y connected?", "number of provinces / groups"
    - Cycle detection in an UNDIRECTED graph ("redundant connection", "valid tree")
    - Kruskal's MST, grouping accounts/emails by shared attributes
Core idea:
    Each set is a tree identified by its root. find(x) walks up to the root;
    union(a, b) attaches one root under the other. Two optimizations make each op
    nearly O(1): PATH COMPRESSION (point nodes straight at the root during find)
    and UNION BY RANK/SIZE (attach the smaller tree under the larger).
Complexity: O(alpha(n)) amortized per op (inverse Ackermann, effectively constant)
Common pitfalls:
    - Comparing x and y directly instead of find(x) and find(y)
    - Forgetting that union should return whether a merge happened (cycle detection)
    - Recursive find can hit recursion limits on huge inputs without union by rank
Practice (NeetCode 150): Number of Connected Components in an Undirected Graph,
    Redundant Connection, Graph Valid Tree, Accounts Merge (related),
    Min Cost to Connect All Points (Kruskal)
"""


# ---------------------------------------------------------------------------
# TEMPLATE
# ---------------------------------------------------------------------------
class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))          # 1. each node is its own root
        self.size = [1] * n                   # 2. size of the tree rooted at i
        self.components = n                   # 3. number of disjoint sets

    def find(self, x: int) -> int:
        # iterative path compression (path halving): point x at its grandparent
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)   # 4. always operate on ROOTS
        if ra == rb:
            return False                      # 5. already connected (edge would form a cycle)
        if self.size[ra] < self.size[rb]:     # 6. union by size: small under large
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.components -= 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)


class UnionFindRank:
    """Variant: union by rank + recursive full path compression."""

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n                   # upper bound on tree height

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])   # point directly at root
        return self.parent[x]

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:    # height grows only on equal ranks
            self.rank[ra] += 1
        return True


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def count_components(n: int, edges: list[list[int]]) -> int:
    uf = UnionFind(n)
    for a, b in edges:
        uf.union(a, b)
    return uf.components


def redundant_connection(edges: list[list[int]]) -> list[int]:
    """First edge whose endpoints are already connected creates the cycle."""
    uf = UnionFindRank(len(edges) + 1)        # nodes are 1-indexed
    for a, b in edges:
        if not uf.union(a, b):
            return [a, b]
    return []


def valid_tree(n: int, edges: list[list[int]]) -> bool:
    """Tree <=> exactly n-1 edges and no cycle (hence connected)."""
    if len(edges) != n - 1:
        return False
    uf = UnionFind(n)
    return all(uf.union(a, b) for a, b in edges)


def accounts_merge(accounts: list[list[str]]) -> list[list[str]]:
    """Union emails that appear in the same account; group by root."""
    email_id: dict[str, int] = {}
    email_name: dict[str, str] = {}
    for name, *emails in accounts:
        for e in emails:
            email_id.setdefault(e, len(email_id))
            email_name[e] = name
    uf = UnionFind(len(email_id))
    for _, first, *rest in accounts:
        for e in rest:
            uf.union(email_id[first], email_id[e])
    groups: dict[int, list[str]] = {}
    for e, i in email_id.items():
        groups.setdefault(uf.find(i), []).append(e)
    return [[email_name[g[0]], *sorted(g)] for g in groups.values()]


if __name__ == "__main__":
    uf = UnionFind(5)
    assert uf.union(0, 1) and uf.union(1, 2)
    assert not uf.union(0, 2)
    assert uf.connected(0, 2) and not uf.connected(0, 3)
    assert uf.components == 3
    assert count_components(5, [[0, 1], [1, 2], [3, 4]]) == 2
    assert redundant_connection([[1, 2], [1, 3], [2, 3]]) == [2, 3]
    assert redundant_connection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]) == [1, 4]
    assert valid_tree(5, [[0, 1], [0, 2], [0, 3], [1, 4]])
    assert not valid_tree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]])
    merged = accounts_merge([["John", "a@x", "b@x"], ["John", "c@x", "a@x"],
                             ["Mary", "m@x"], ["John", "z@x"]])
    assert sorted(merged) == [["John", "a@x", "b@x", "c@x"], ["John", "z@x"], ["Mary", "m@x"]]
    print("13_union_find.py: all examples passed")

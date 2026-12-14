"""01 - collections in interviews: Counter, defaultdict, deque, OrderedDict.

Each example: the hand-rolled version an interviewer often sees, then the idiomatic
library version. Both are checked against each other so you can trust either.

API tour of the module: ../python_fundamentals/05_collections.py
"""

from collections import Counter, OrderedDict, defaultdict, deque


# =========================================================================== Counter
# Reach for it when: "frequency", "count", "most common", "anagram", "can X be built from Y".

def is_anagram_manual(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    counts: dict[str, int] = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in t:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return True


def is_anagram(s: str, t: str) -> bool:
    return Counter(s) == Counter(t)  # O(n); sorted(s) == sorted(t) is O(n log n)


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    return [x for x, _ in Counter(nums).most_common(k)]  # most_common(k) uses a heap: O(n log k)


def can_construct(ransom_note: str, magazine: str) -> bool:
    # Counter subtraction drops zero/negative counts: anything left = missing letters
    return not (Counter(ransom_note) - Counter(magazine))


def first_unique_char(s: str) -> int:
    counts = Counter(s)
    return next((i for i, ch in enumerate(s) if counts[ch] == 1), -1)


def demo_counter():
    for s, t in [("anagram", "nagaram"), ("rat", "car"), ("", ""), ("ab", "a")]:
        assert is_anagram(s, t) == is_anagram_manual(s, t)
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert can_construct("aa", "aab") and not can_construct("aa", "ab")
    assert first_unique_char("leetcode") == 0 and first_unique_char("aabb") == -1
    # missing key -> 0, never KeyError
    assert Counter("abc")["z"] == 0


# =========================================================================== defaultdict
# Reach for it when: building a graph / adjacency list, grouping items by a key.

def group_anagrams_manual(words: list[str]) -> list[list[str]]:
    groups: dict[str, list[str]] = {}
    for w in words:
        key = "".join(sorted(w))
        if key not in groups:  # the check defaultdict removes
            groups[key] = []
        groups[key].append(w)
    return list(groups.values())


def group_anagrams(words: list[str]) -> list[list[str]]:
    groups: defaultdict[tuple[str, ...], list[str]] = defaultdict(list)
    for w in words:
        groups[tuple(sorted(w))].append(w)
    return list(groups.values())


def build_graph(edges: list[tuple[int, int]], directed: bool = False) -> defaultdict[int, list[int]]:
    graph: defaultdict[int, list[int]] = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)
    return graph


def demo_defaultdict():
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    norm = lambda groups: sorted(sorted(g) for g in groups)  # noqa: E731
    assert norm(group_anagrams(words)) == norm(group_anagrams_manual(words))
    g = build_graph([(0, 1), (1, 2)])
    assert g[1] == [0, 2]
    # Gotcha: READING a missing key also inserts it. Use `key in d` or d.get() to check.
    assert g[99] == [] and 99 in g


# =========================================================================== deque
# Reach for it when: BFS queue, sliding window, "last k items", popping from the front.

def shortest_path_grid(grid: list[str]) -> int:
    """BFS from top-left to bottom-right through '.' cells; -1 if unreachable."""
    rows, cols = len(grid), len(grid[0])
    if grid[0][0] == "#" or grid[-1][-1] == "#":
        return -1
    queue = deque([(0, 0, 0)])  # list.pop(0) here would be O(n) per pop
    seen = {(0, 0)}
    while queue:
        r, c, dist = queue.popleft()  # O(1)
        if (r, c) == (rows - 1, cols - 1):
            return dist
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "." and (nr, nc) not in seen:
                seen.add((nr, nc))
                queue.append((nr, nc, dist + 1))
    return -1


def sliding_window_max(nums: list[int], k: int) -> list[int]:
    """Monotonic deque of indices: front is always the max of the current window. O(n)."""
    dq: deque[int] = deque()
    out = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:  # smaller items can never be a future max
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:  # front fell out of the window
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out


def moving_average(stream: list[int], size: int) -> list[float]:
    window: deque[int] = deque(maxlen=size)  # maxlen auto-evicts the oldest item
    total, out = 0, []
    for x in stream:
        if len(window) == size:
            total -= window[0]
        window.append(x)
        total += x
        out.append(total / len(window))
    return out


def demo_deque():
    assert shortest_path_grid(["..", ".."]) == 2
    assert shortest_path_grid([".#", "#."]) == -1
    assert shortest_path_grid(["...", "##.", "..."]) == 4
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    brute = [max(nums[i : i + 3]) for i in range(len(nums) - 2)]
    assert sliding_window_max(nums, 3) == brute == [3, 3, 5, 5, 6, 7]
    assert moving_average([1, 10, 3, 5], 3) == [1.0, 5.5, 14 / 3, 6.0]


# =========================================================================== OrderedDict
# Reach for it when: LRU cache, "keep insertion order AND move items to the end".
# (Plain dicts keep insertion order too, but have no O(1) move_to_end / popitem(last=False).)

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.data: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.data:
            return -1
        self.data.move_to_end(key)  # mark as most recently used
        return self.data[key]

    def put(self, key: int, value: int) -> None:
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)  # evict least recently used (the front)


def demo_ordereddict():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1  # order now: 2, 1
    cache.put(3, 3)  # evicts 2
    assert cache.get(2) == -1 and cache.get(3) == 3
    # Interview note: they may ask you to build this with a dict + doubly linked list
    # instead (see neetcode150/06_linked_list/09_lru_cache.py). Offer OrderedDict first.


if __name__ == "__main__":
    demo_counter()
    demo_defaultdict()
    demo_deque()
    demo_ordereddict()
    print("01_collections_in_interviews: all checks passed")

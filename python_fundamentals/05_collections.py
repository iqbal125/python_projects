"""05 - collections: Counter, defaultdict, deque, OrderedDict, namedtuple, ChainMap."""

from collections import ChainMap, Counter, OrderedDict, defaultdict, deque, namedtuple


def demo_counter():
    c = Counter("abracadabra")
    assert c["a"] == 5 and c["z"] == 0  # missing keys count as 0 (no KeyError)
    # ties are ordered by first insertion ('b' seen before 'r')
    assert c.most_common(2) == [("a", 5), ("b", 2)]
    assert c.most_common(1)[0][0] == "a"
    # anagram check
    assert Counter("listen") == Counter("silent")
    # arithmetic: + adds, - subtracts and DROPS non-positive counts
    a, b = Counter(a=3, b=1), Counter(a=1, b=2)
    assert a + b == Counter(a=4, b=3)
    assert a - b == Counter(a=2)  # b would be -1 -> dropped
    assert a & b == Counter(a=1, b=1)  # min
    assert a | b == Counter(a=3, b=2)  # max
    # "can ransom note be built from magazine?"
    note, magazine = "aab", "abac"
    assert not (Counter(note) - Counter(magazine))  # empty difference -> buildable
    assert Counter(note) <= Counter(magazine)  # multiset inclusion (3.10+)
    assert Counter("aab") - Counter("abc") == Counter(a=1)  # one 'a' short
    # subtract keeps zero/negatives (unlike -)
    d = Counter(a=1)
    d.subtract(Counter(a=3))
    assert d["a"] == -2
    assert sorted(Counter(x=2, y=1).elements()) == ["x", "x", "y"]
    assert Counter([1, 1, 2]).total() == 3  # 3.10+
    c.update("aa")  # adds counts
    assert c["a"] == 7


def demo_defaultdict():
    # factory called for missing keys -> no need for setdefault/get
    graph = defaultdict(list)
    for u, v in [(1, 2), (1, 3), (2, 3)]:
        graph[u].append(v)
        graph[v].append(u)
    assert graph[1] == [2, 3] and graph[3] == [1, 2]
    freq = defaultdict(int)
    for w in "a b a".split():
        freq[w] += 1
    assert freq == {"a": 2, "b": 1}
    uniq = defaultdict(set)
    uniq["k"].add(1)
    uniq["k"].add(1)
    assert uniq["k"] == {1}
    # GOTCHA: merely reading a missing key inserts it
    _ = freq["zzz"]
    assert "zzz" in freq
    # use `in` or .get() to check without inserting
    assert freq.get("nope") is None and "nope" not in freq
    # nested / arbitrarily deep
    nested = defaultdict(lambda: defaultdict(int))
    nested["x"]["y"] += 1
    assert nested["x"]["y"] == 1
    tree = lambda: defaultdict(tree)  # autovivifying trie
    trie = tree()
    trie["c"]["a"]["t"]["$"] = True
    assert "t" in trie["c"]["a"]


def demo_deque():
    # O(1) appends/pops at BOTH ends (list.pop(0) is O(n)); O(n) random access mid
    q = deque([1, 2, 3])
    q.append(4)
    q.appendleft(0)
    assert list(q) == [0, 1, 2, 3, 4]
    assert q.popleft() == 0 and q.pop() == 4
    # BFS queue
    order, frontier = [], deque([1])
    children = {1: [2, 3], 2: [4], 3: [], 4: []}
    while frontier:
        node = frontier.popleft()
        order.append(node)
        frontier.extend(children[node])
    assert order == [1, 2, 3, 4]
    # rotate: positive -> right
    r = deque([1, 2, 3, 4])
    r.rotate(1)
    assert list(r) == [4, 1, 2, 3]
    r.rotate(-2)
    assert list(r) == [2, 3, 4, 1]
    # maxlen: fixed-size sliding buffer (oldest dropped automatically)
    last3 = deque(maxlen=3)
    for i in range(5):
        last3.append(i)
    assert list(last3) == [2, 3, 4]
    assert q[0] == 1 and q[-1] == 3  # peek both ends


class LRUCache:
    """Classic interview LRU on OrderedDict: O(1) get/put."""

    def __init__(self, capacity: int):
        self.cap = capacity
        self.data: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.data:
            return -1
        self.data.move_to_end(key)  # mark most-recently used
        return self.data[key]

    def put(self, key: int, value: int) -> None:
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.cap:
            self.data.popitem(last=False)  # evict least-recently used (front)


def demo_ordereddict():
    od = OrderedDict.fromkeys("abc")
    od.move_to_end("a")
    assert list(od) == ["b", "c", "a"]
    od.move_to_end("a", last=False)
    assert list(od) == ["a", "b", "c"]
    assert od.popitem(last=False)[0] == "a"
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)  # evicts 2
    assert cache.get(2) == -1 and cache.get(3) == 3


def demo_namedtuple():
    Point = namedtuple("Point", ["x", "y"])
    p = Point(1, 2)
    assert p.x == 1 and p[1] == 2 and p == (1, 2)  # still a tuple
    x, y = p
    assert p._replace(x=9) == Point(9, 2)  # immutable -> returns new
    assert p._asdict() == {"x": 1, "y": 2}
    # (typing.NamedTuple is the class-syntax equivalent with type hints)


def demo_chainmap():
    # layered lookup: first mapping that has the key wins (e.g., scopes / config)
    defaults = {"color": "red", "size": "M"}
    user = {"color": "blue"}
    cfg = ChainMap(user, defaults)
    assert cfg["color"] == "blue" and cfg["size"] == "M"
    child = cfg.new_child({"size": "L"})
    assert child["size"] == "L" and cfg["size"] == "M"


if __name__ == "__main__":
    demo_counter()
    demo_defaultdict()
    demo_deque()
    demo_ordereddict()
    demo_namedtuple()
    demo_chainmap()
    print("05_collections: all checks passed")

"""04 - Dicts and sets: hash tables with O(1) average lookup/insert/delete."""


def demo_dict_basics():
    d = {"a": 1, "b": 2}
    assert d["a"] == 1
    assert d.get("z") is None and d.get("z", 0) == 0  # no KeyError
    # counting idiom without Counter
    counts: dict[str, int] = {}
    for ch in "hello":
        counts[ch] = counts.get(ch, 0) + 1
    assert counts == {"h": 1, "e": 1, "l": 2, "o": 1}
    # setdefault: insert default if missing, return the value (grouping idiom)
    groups: dict[int, list[str]] = {}
    for w in ["hi", "yo", "hey"]:
        groups.setdefault(len(w), []).append(w)
    assert groups == {2: ["hi", "yo"], 3: ["hey"]}
    # pop with default
    assert d.pop("a") == 1 and d.pop("zzz", None) is None
    assert "a" not in d
    # popitem removes last inserted (LIFO)
    e = {"x": 1, "y": 2}
    assert e.popitem() == ("y", 2)


def demo_views_and_iteration():
    d = {"a": 1, "b": 2, "c": 3}
    assert list(d) == ["a", "b", "c"]  # iterating a dict yields keys
    assert list(d.keys()) == ["a", "b", "c"] and list(d.values()) == [1, 2, 3]
    assert [f"{k}{v}" for k, v in d.items()] == ["a1", "b2", "c3"]
    # insertion order preserved (guaranteed since 3.7)
    d["z"] = 0
    d["a"] = 100  # updating does NOT move the key
    assert list(d) == ["a", "b", "c", "z"]
    # key views support set ops
    assert d.keys() & {"a", "q"} == {"a"}
    # key with max value
    assert max(d, key=d.get) == "a"
    # sort dict by value
    assert sorted(d.items(), key=lambda kv: kv[1]) == [("z", 0), ("b", 2), ("c", 3), ("a", 100)]


def demo_merge_update():
    a, b = {"x": 1, "y": 2}, {"y": 20, "z": 30}
    assert a | b == {"x": 1, "y": 20, "z": 30}  # 3.9+: right side wins
    assert {**a, **b} == a | b  # older idiom
    c = dict(a)
    c.update(b)
    assert c == a | b
    a |= {"w": 0}  # in-place merge
    assert a == {"x": 1, "y": 2, "w": 0}
    assert dict.fromkeys("abc", 0) == {"a": 0, "b": 0, "c": 0}


def demo_comprehensions():
    squares = {x: x * x for x in range(4)}
    assert squares == {0: 0, 1: 1, 2: 4, 3: 9}
    inverted = {v: k for k, v in squares.items()}
    assert inverted[9] == 3
    evens_only = {k: v for k, v in squares.items() if k % 2 == 0}
    assert evens_only == {0: 0, 2: 4}
    # value -> index map (common for two-sum style lookups)
    idx = {v: i for i, v in enumerate([7, 8, 9])}
    assert idx[9] == 2


def demo_delete_while_iterating():
    d = {"a": 1, "b": 2, "c": 3}
    try:
        for k in d:
            if d[k] % 2:
                del d[k]  # RuntimeError: dictionary changed size during iteration
        raise AssertionError
    except RuntimeError:
        pass
    d = {"a": 1, "b": 2, "c": 3}
    for k in list(d):  # iterate over a snapshot of keys
        if d[k] % 2:
            del d[k]
    assert d == {"b": 2}
    # or rebuild with a comprehension
    d2 = {k: v for k, v in {"a": 1, "b": 2}.items() if v % 2 == 0}
    assert d2 == {"b": 2}


def demo_sets():
    a, b = {1, 2, 3}, {3, 4}
    assert a | b == {1, 2, 3, 4}  # union
    assert a & b == {3}  # intersection
    assert a - b == {1, 2}  # difference
    assert a ^ b == {1, 2, 4}  # symmetric difference
    assert {1, 2} <= a and {1, 2} < a and a >= {3}  # subset / proper subset / superset
    assert a.isdisjoint({9})
    s = set()  # NOTE: {} is an empty DICT
    s.add(1)
    s.update([2, 3])
    s.discard(99)  # no error if missing
    s.remove(1)  # KeyError if missing
    assert s == {2, 3}
    # dedupe preserving order (dict keys keep insertion order)
    assert list(dict.fromkeys([3, 1, 3, 2, 1])) == [3, 1, 2]
    assert sorted(set("banana")) == ["a", "b", "n"]
    # set comprehension
    assert {x % 3 for x in range(10)} == {0, 1, 2}


def demo_frozenset_and_hashability():
    # set is unhashable; frozenset is immutable + hashable -> can be a key
    seen = {frozenset({1, 2}): "pair"}
    assert seen[frozenset({2, 1})] == "pair"  # order-independent key
    # tuples as keys for coordinates / composite state
    dist = {(0, 0): 0}
    dist[(0, 1)] = 1
    assert dist[0, 1] == 1
    # anagram grouping with sorted tuple key
    groups: dict[tuple[str, ...], list[str]] = {}
    for w in ["eat", "tea", "tan", "ate", "nat"]:
        groups.setdefault(tuple(sorted(w)), []).append(w)
    assert sorted(map(sorted, groups.values())) == [["ate", "eat", "tea"], ["nat", "tan"]]


def demo_membership_complexity():
    # `x in list` is O(n); `x in set/dict` is O(1) average.
    big_list = list(range(10_000))
    big_set = set(big_list)
    assert 9_999 in big_list and 9_999 in big_set
    # Convert once if you'll test membership repeatedly.
    banned = set(["x", "y"])
    assert [w for w in "a x b y".split() if w not in banned] == ["a", "b"]


if __name__ == "__main__":
    demo_dict_basics()
    demo_views_and_iteration()
    demo_merge_update()
    demo_comprehensions()
    demo_delete_while_iterating()
    demo_sets()
    demo_frozenset_and_hashability()
    demo_membership_complexity()
    print("04_dicts_and_sets: all checks passed")

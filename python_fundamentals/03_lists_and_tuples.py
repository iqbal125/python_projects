"""03 - Lists and tuples.

list: mutable dynamic array. tuple: immutable, hashable (if contents are).
"""

import copy


def demo_indexing_slicing():
    a = [10, 20, 30, 40, 50]
    assert a[0] == 10 and a[-1] == 50 and a[-2] == 40
    assert a[1:3] == [20, 30] and a[::2] == [10, 30, 50] and a[::-1] == [50, 40, 30, 20, 10]
    # slice assignment can resize
    b = a[:]
    b[1:3] = [0]
    assert b == [10, 0, 40, 50]
    del b[:2]
    assert b == [40, 50]
    # last k elements / all but last
    assert a[-2:] == [40, 50] and a[:-1] == [10, 20, 30, 40]


def demo_copying():
    a = [[1, 2], [3]]
    s1, s2, s3 = a[:], list(a), a.copy()  # all SHALLOW copies
    assert s1 == s2 == s3 == a and s1 is not a
    s1[0].append(99)  # inner list is shared!
    assert a[0] == [1, 2, 99]
    d = copy.deepcopy(a)  # recursively copies nested objects
    d[0].append(100)
    assert a[0] == [1, 2, 99] and d[0] == [1, 2, 99, 100]


def demo_methods():
    a = [3, 1]
    a.append(4)  # O(1) amortized
    a.extend([1, 5])  # add many; same as a += [1, 5]
    assert a == [3, 1, 4, 1, 5]
    a.insert(0, 9)  # O(n)
    assert a == [9, 3, 1, 4, 1, 5]
    assert a.pop() == 5  # O(1) from end
    assert a.pop(0) == 9  # O(n) from front -> use deque for queues
    a.remove(1)  # removes FIRST occurrence; ValueError if missing
    assert a == [3, 4, 1]
    assert a.index(4) == 1 and a.count(1) == 1
    a.reverse()
    assert a == [1, 4, 3]
    a.clear()
    assert a == []
    # append vs extend
    x = [1]
    x.append([2, 3])
    y = [1]
    y.extend([2, 3])
    assert x == [1, [2, 3]] and y == [1, 2, 3]


def demo_2d_grids():
    rows, cols = 3, 4
    # GOTCHA: [[0]*cols]*rows makes `rows` references to the SAME inner list
    bad = [[0] * cols] * rows
    bad[0][0] = 1
    assert bad[1][0] == 1  # every row changed!
    # correct: comprehension creates a fresh list per row
    grid = [[0] * cols for _ in range(rows)]
    grid[0][0] = 1
    assert grid[1][0] == 0
    # [0]*n is fine for immutable elements (ints), only the outer * is the trap
    # 4-directional neighbors with bounds check
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    r, c = 0, 0
    nbrs = [(r + dr, c + dc) for dr, dc in dirs if 0 <= r + dr < rows and 0 <= c + dc < cols]
    assert sorted(nbrs) == [(0, 1), (1, 0)]
    # transpose / rotate 90 degrees clockwise
    m = [[1, 2], [3, 4]]
    assert [list(row) for row in zip(*m)] == [[1, 3], [2, 4]]
    assert [list(row) for row in zip(*m[::-1])] == [[3, 1], [4, 2]]
    # flatten
    assert [x for row in m for x in row] == [1, 2, 3, 4]


def demo_unpacking_swapping():
    a, b = 1, 2
    a, b = b, a  # swap via tuple packing/unpacking
    assert (a, b) == (2, 1)
    first, *rest = [1, 2, 3, 4]
    assert first == 1 and rest == [2, 3, 4]
    *init, last = [1, 2, 3]
    assert init == [1, 2] and last == 3
    head, *_, tail = range(5)
    assert (head, tail) == (0, 4)
    (x, y), z = (1, 2), 3  # nested
    assert (x, y, z) == (1, 2, 3)
    arr = [5, 6, 7]
    arr[0], arr[2] = arr[2], arr[0]  # swap elements in place
    assert arr == [7, 6, 5]
    merged = [*[1, 2], *[3]]
    assert merged == [1, 2, 3]


def demo_tuples():
    t = (1, 2, 3)
    single = (1,)  # trailing comma makes a tuple; (1) is just int 1
    assert isinstance(single, tuple) and not isinstance((1), tuple)
    try:
        t[0] = 9  # type: ignore[index]
        raise AssertionError
    except TypeError:
        pass
    # hashable -> usable as dict keys / set members (lists are not)
    visited = {(0, 0), (1, 2)}
    assert (1, 2) in visited
    memo = {(2, 3): 10}
    assert memo[2, 3] == 10  # parentheses optional in subscription
    # tuples compare lexicographically -- the basis for multi-key sorting
    assert (1, 2) < (1, 3) < (2, 0)
    assert t.count(2) == 1 and t.index(3) == 2


def demo_sort_stability():
    # Python's sort (Timsort) is STABLE: equal keys keep their original order.
    recs = [("b", 2), ("a", 1), ("c", 2), ("d", 1)]
    assert sorted(recs, key=lambda r: r[1]) == [("a", 1), ("d", 1), ("b", 2), ("c", 2)]
    # so you can sort by secondary key first, then primary key
    tmp = sorted(recs, key=lambda r: r[0], reverse=True)
    res = sorted(tmp, key=lambda r: r[1])
    assert res == [("d", 1), ("a", 1), ("c", 2), ("b", 2)]


if __name__ == "__main__":
    demo_indexing_slicing()
    demo_copying()
    demo_methods()
    demo_2d_grids()
    demo_unpacking_swapping()
    demo_tuples()
    demo_sort_stability()
    print("03_lists_and_tuples: all checks passed")

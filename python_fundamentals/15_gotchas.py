"""15 - Python gotchas that bite in interviews."""

import copy
import math
import sys


def gotcha_mutable_default():
    def add(x, acc=[]):  # default created ONCE at def time
        acc.append(x)
        return acc

    assert add(1) == [1] and add(2) == [1, 2]
    # fix: acc=None, then `if acc is None: acc = []`


def gotcha_is_vs_eq():
    a, b = [1, 2], [1, 2]
    assert a == b and a is not b  # == compares value, `is` compares identity
    # Use `is` only for singletons: None, True, False, sentinels
    x = None
    assert x is None
    # small int caching (-5..256) is a CPython implementation detail
    i, j = int("256"), int("256")
    k, m = int("257"), int("257")
    assert i is j  # cached
    assert k is not m  # NOT cached -> never use `is` to compare numbers/strings
    assert k == m


def gotcha_copies():
    grid = [[1, 2], [3, 4]]
    shallow = grid.copy()  # or grid[:] / list(grid)
    deep = copy.deepcopy(grid)
    grid[0][0] = 99
    assert shallow[0][0] == 99 and deep[0][0] == 1
    # 2D aliasing
    bad = [[0] * 3] * 2
    bad[0][0] = 1
    assert bad == [[1, 0, 0], [1, 0, 0]]
    good = [[0] * 3 for _ in range(2)]
    good[0][0] = 1
    assert good == [[1, 0, 0], [0, 0, 0]]
    # backtracking: append a COPY of the path, not the path itself
    res, path = [], [1]
    res.append(path)
    res.append(path[:])
    path.append(2)
    assert res == [[1, 2], [1]]


def gotcha_modify_while_iterating():
    nums = [1, 2, 2, 3]
    for x in nums:
        if x == 2:
            nums.remove(x)  # shifts elements -> skips the next one
    assert nums == [1, 2, 3]  # one 2 survived!
    nums = [1, 2, 2, 3]
    nums = [x for x in nums if x != 2]  # build a new list instead
    assert nums == [1, 3]
    # or iterate backwards when deleting by index
    nums = [1, 2, 2, 3]
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] == 2:
            del nums[i]
    assert nums == [1, 3]


def gotcha_negative_division():
    # // floors toward -infinity; % takes the sign of the DIVISOR
    assert -7 // 2 == -4 and -7 % 2 == 1
    assert 7 // -2 == -4 and 7 % -2 == -1
    # C/Java-style truncation toward zero:
    assert int(-7 / 2) == -3 and math.trunc(-7 / 2) == -3
    # exact for huge ints (no float): sign * (abs // abs)
    a, b = -7, 2
    q = abs(a) // abs(b) * (1 if (a < 0) == (b < 0) else -1)
    assert q == -3
    assert math.fmod(-7, 2) == -1.0  # C-style remainder
    # Python's % is great for wrap-around indices: (i - 1) % n never negative
    assert (0 - 1) % 5 == 4
    assert 7 / 2 == 3.5 and isinstance(4 / 2, float)  # / always returns float


def gotcha_floats():
    assert 0.1 + 0.2 != 0.3
    assert math.isclose(0.1 + 0.2, 0.3)
    assert abs((0.1 + 0.2) - 0.3) < 1e-9
    assert int(2.999999) == 2  # truncates
    assert float("nan") != float("nan")  # NaN != itself; use math.isnan
    assert math.isnan(float("nan"))
    # floats lose integer precision past 2**53 -> keep big math in ints
    assert float(2**53) == float(2**53 + 1)
    assert int(1e23) != 10**23  # float literal 1e23 isn't exactly 10**23


def gotcha_string_immutability():
    s = "abc"
    try:
        s[0] = "z"  # type: ignore[index]
        raise AssertionError
    except TypeError:
        pass
    # Repeated s += x in a loop can be O(n^2); use list + "".join (O(n)).
    parts = [str(i) for i in range(1000)]
    assert len("".join(parts)) == sum(map(len, parts))


def gotcha_recursion_limit():
    limit = sys.getrecursionlimit()  # default 1000
    assert limit >= 1000

    def depth(n):
        return 0 if n == 0 else 1 + depth(n - 1)

    try:
        depth(limit + 100)
        raise AssertionError
    except RecursionError:
        pass
    # Raise it for deep DFS (also may need threading.stack_size for very deep recursion):
    sys.setrecursionlimit(5000)
    assert depth(3000) == 3000
    sys.setrecursionlimit(limit)  # restore. Better: convert to iterative with an explicit stack.


counter = 0


def gotcha_scoping():
    def read_only():
        return counter + 1  # reading a global needs no declaration

    def inc():
        global counter  # needed to REBIND a module-level name
        counter += 1
        return counter

    assert read_only() == 1 and inc() == 1 and counter == 1

    def broken():
        x = 1

        def inner():
            x += 1  # assignment makes x local to inner -> read before assignment
            return x

        return inner()

    try:
        broken()
        raise AssertionError
    except UnboundLocalError:  # fix: `nonlocal x`
        pass


def gotcha_truthiness_and_comparisons():
    for falsy in (0, 0.0, "", [], {}, set(), (), None, False):
        assert not falsy
    # `if x:` vs `if x is not None:` -- 0 and "" are valid values but falsy!
    def first_or_default(val, default=10):
        return val if val is not None else default

    assert first_or_default(0) == 0 and (0 or 10) == 10
    # chained comparisons: a < b < c means (a < b) and (b < c)
    x = 5
    assert 1 < x < 10 and not (1 < x > 10)
    assert (1 == 1 in [1]) is True  # (1 == 1) and (1 in [1]) -- surprising!
    assert (False == False in [False]) is True


def gotcha_sort_and_dicts():
    nums = [3, 1, 2]
    assert nums.sort() is None  # in-place, returns None -> `nums = nums.sort()` loses data
    assert sorted((3, 1)) == [1, 3]  # sorted() returns a new LIST from any iterable
    # dicts preserve INSERTION order (3.7+); sets have NO reliable order
    d = {"b": 1, "a": 2}
    assert list(d) == ["b", "a"]
    assert {1: "int", 1.0: "float", True: "bool"} == {1: "bool"}  # 1 == 1.0 == True hash equal


def gotcha_tuple_plus_equals():
    t = ([1],)
    try:
        t[0] += [2]  # list is extended in place, THEN tuple item assignment fails
        raise AssertionError
    except TypeError:
        pass
    assert t == ([1, 2],)  # ...but the mutation already happened!
    # Also: a += b mutates lists in place; a = a + b creates a new list
    a = [1]
    alias = a
    a += [2]
    assert alias == [1, 2]
    a = a + [3]
    assert alias == [1, 2]


if __name__ == "__main__":
    gotcha_mutable_default()
    gotcha_is_vs_eq()
    gotcha_copies()
    gotcha_modify_while_iterating()
    gotcha_negative_division()
    gotcha_floats()
    gotcha_string_immutability()
    gotcha_recursion_limit()
    gotcha_scoping()
    gotcha_truthiness_and_comparisons()
    gotcha_sort_and_dicts()
    gotcha_tuple_plus_equals()
    print("15_gotchas: all checks passed")

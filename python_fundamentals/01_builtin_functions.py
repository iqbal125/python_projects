"""01 - Built-in functions you reach for constantly in interviews.

Run: python 01_builtin_functions.py
"""

import io
import sys


def demo_len_range_enumerate():
    assert len([1, 2, 3]) == 3 and len("abc") == 3 and len({}) == 0
    # range(start, stop, step) -- stop is exclusive; negative step counts down
    assert list(range(5)) == [0, 1, 2, 3, 4]
    assert list(range(2, 10, 3)) == [2, 5, 8]
    assert list(range(5, 0, -1)) == [5, 4, 3, 2, 1]
    # enumerate gives (index, value); start= changes the first index only
    assert list(enumerate("ab")) == [(0, "a"), (1, "b")]
    assert list(enumerate("ab", start=1)) == [(1, "a"), (2, "b")]


def demo_zip():
    names, ages = ["a", "b", "c"], [1, 2, 3]
    assert list(zip(names, ages)) == [("a", 1), ("b", 2), ("c", 3)]
    # zip stops at the shortest iterable silently...
    assert list(zip([1, 2, 3], "ab")) == [(1, "a"), (2, "b")]
    # ...unless strict=True (3.10+), which raises on length mismatch
    try:
        list(zip([1, 2, 3], "ab", strict=True))
        raise AssertionError("should have raised")
    except ValueError:
        pass
    # "unzip" = zip(*pairs); also transposes a matrix
    pairs = [("a", 1), ("b", 2)]
    letters, nums = zip(*pairs)
    assert letters == ("a", "b") and nums == (1, 2)
    matrix = [[1, 2, 3], [4, 5, 6]]
    assert [list(r) for r in zip(*matrix)] == [[1, 4], [2, 5], [3, 6]]
    # build a dict from two lists
    assert dict(zip(names, ages)) == {"a": 1, "b": 2, "c": 3}


def demo_sorting():
    words = ["banana", "Apple", "cherry", "fig"]
    # sorted() returns a NEW list; list.sort() sorts in place and returns None
    assert sorted(words) == ["Apple", "banana", "cherry", "fig"]  # uppercase < lowercase
    assert sorted(words, key=str.lower) == ["Apple", "banana", "cherry", "fig"]
    assert sorted(words, key=len, reverse=True) == ["banana", "cherry", "Apple", "fig"]
    # multi-key: tuple key. Negate numbers for "descending on that key only".
    people = [("bob", 25), ("amy", 30), ("cat", 25)]
    by_age_desc_then_name = sorted(people, key=lambda p: (-p[1], p[0]))
    assert by_age_desc_then_name == [("amy", 30), ("bob", 25), ("cat", 25)]
    nums = [3, 1, 2]
    assert nums.sort() is None and nums == [1, 2, 3]


def demo_min_max_sum():
    assert max([3, 7, 2]) == 7 and min(3, 7, 2) == 2
    assert max(["aa", "b", "cccc"], key=len) == "cccc"
    # empty iterable raises unless default= is given
    assert max([], default=0) == 0
    # argmax idiom
    arr = [4, 9, 1]
    assert max(range(len(arr)), key=arr.__getitem__) == 1
    assert sum([1, 2, 3]) == 6
    assert sum([1, 2, 3], start=10) == 16
    assert sum([[1], [2, 3]], []) == [1, 2, 3]  # works, but O(n^2): prefer chain
    # any/all short-circuit; all([]) is True, any([]) is False
    assert any(x > 5 for x in [1, 6]) and all(x > 0 for x in [1, 6])
    assert all([]) is True and any([]) is False


def demo_map_filter_reversed():
    # comprehensions are usually more readable than map/filter
    assert list(map(int, ["1", "2"])) == [1, 2] == [int(s) for s in ["1", "2"]]
    assert list(filter(None, [0, 1, "", "a"])) == [1, "a"]  # None -> truthiness
    assert list(filter(lambda x: x % 2, range(5))) == [1, 3]
    # reversed returns an iterator (no copy); works on sequences
    assert list(reversed([1, 2, 3])) == [3, 2, 1]
    assert "".join(reversed("abc")) == "cba"


def demo_numbers():
    assert abs(-5) == 5
    assert divmod(17, 5) == (3, 2)  # (quotient, remainder) in one call
    assert pow(2, 10) == 1024
    assert pow(3, 200, 13) == (3**200) % 13  # fast modular exponentiation
    assert pow(3, -1, 7) == 5  # modular inverse (3.8+): 3*5 % 7 == 1
    # round() uses banker's rounding (round half to even)!
    assert round(2.5) == 2 and round(3.5) == 4 and round(0.5) == 0
    assert round(3.14159, 2) == 3.14
    # char <-> code point
    assert ord("a") == 97 and chr(97) == "a"
    assert chr(ord("a") + 2) == "c"
    # base conversion
    assert int("ff", 16) == 255 and int("1010", 2) == 10 and int("0x1f", 0) == 31
    assert bin(10) == "0b1010" and hex(255) == "0xff" and oct(8) == "0o10"
    assert format(10, "b") == "1010" and format(5, "08b") == "00000101"
    assert bin(13).count("1") == 3 and (13).bit_count() == 3  # popcount (3.10+)


def demo_introspection():
    assert isinstance(True, int)  # bool is a subclass of int!
    assert isinstance(3, (int, float))  # tuple of types
    assert hash((1, 2)) == hash((1, 2))  # hashable -> usable as dict key/set member
    try:
        hash([1, 2])
        raise AssertionError
    except TypeError:
        pass  # lists are unhashable
    a = [1]
    b = a
    assert id(a) == id(b)  # same object


def demo_iter_next():
    it = iter([1, 2])
    assert next(it) == 1 and next(it) == 2
    assert next(it, None) is None  # default instead of StopIteration
    # first match or default -- very common idiom
    assert next((x for x in [1, 4, 6] if x % 2 == 0), -1) == 4
    # iter(callable, sentinel): call until sentinel returned
    data = iter([3, 2, 0, 9])
    assert list(iter(lambda: next(data), 0)) == [3, 2]


def demo_print_and_input():
    buf = io.StringIO()
    print(1, 2, 3, sep=",", end="!\n", file=buf)
    print(*[4, 5], file=buf)  # unpack a list into print
    assert buf.getvalue() == "1,2,3!\n4 5\n"

    # input-parsing idioms (simulate stdin)
    old = sys.stdin
    sys.stdin = io.StringIO("3 4\n1 2 3\nhello world\n")
    try:
        n, m = map(int, input().split())
        arr = list(map(int, input().split()))
        words = input().split()
    finally:
        sys.stdin = old
    assert (n, m, arr, words) == (3, 4, [1, 2, 3], ["hello", "world"])


if __name__ == "__main__":
    demo_len_range_enumerate()
    demo_zip()
    demo_sorting()
    demo_min_max_sum()
    demo_map_filter_reversed()
    demo_numbers()
    demo_introspection()
    demo_iter_next()
    demo_print_and_input()
    print("01_builtin_functions: all checks passed")

"""08 - Comprehensions, generators, and the iterator protocol."""

import itertools
import sys


def demo_comprehensions():
    assert [x * x for x in range(5)] == [0, 1, 4, 9, 16]
    assert [x for x in range(10) if x % 3 == 0] == [0, 3, 6, 9]  # filter
    assert ["even" if x % 2 == 0 else "odd" for x in range(3)] == ["even", "odd", "even"]  # map w/ ternary
    # nested: read left-to-right like nested for loops
    pairs = [(i, j) for i in range(3) for j in range(i + 1, 3)]
    assert pairs == [(0, 1), (0, 2), (1, 2)]
    matrix = [[1, 2], [3, 4]]
    assert [x for row in matrix for x in row] == [1, 2, 3, 4]  # flatten
    assert [[row[i] for row in matrix] for i in range(2)] == [[1, 3], [2, 4]]  # transpose
    assert {c: ord(c) for c in "ab"} == {"a": 97, "b": 98}
    assert {len(w) for w in ["hi", "yo", "hey"]} == {2, 3}
    # walrus (:=) to reuse a computed value inside a comprehension (3.8+)
    assert [y for x in range(6) if (y := x * x) > 10] == [16, 25]
    # comprehension variables don't leak into the enclosing scope (unlike for loops)


def demo_generator_expressions():
    # (...) instead of [...] -> lazy, O(1) memory; ideal to feed sum/any/max/etc.
    assert sum(x * x for x in range(4)) == 14  # no extra parens needed as sole arg
    gen = (x for x in range(3))
    assert sys.getsizeof(gen) < sys.getsizeof(list(range(10_000)))
    assert list(gen) == [0, 1, 2]
    assert list(gen) == []  # GOTCHA: generators are single-use (exhausted)
    assert any(c.isdigit() for c in "ab3")  # short-circuits on first True


def countdown(n: int):
    """A generator function: `yield` pauses and resumes with local state intact."""
    while n > 0:
        yield n
        n -= 1


def fib_gen():
    a, b = 0, 1
    while True:  # infinite is fine: consumer decides how much to take
        yield a
        a, b = b, a + b


def flatten(nested):
    """Recursively flatten arbitrary nesting using `yield from`."""
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)  # delegate to sub-generator
        else:
            yield item


def demo_generators():
    assert list(countdown(3)) == [3, 2, 1]
    g = countdown(2)
    assert next(g) == 2 and next(g) == 1
    assert next(g, "done") == "done"  # StopIteration -> default
    assert list(itertools.islice(fib_gen(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13]
    assert list(flatten([1, [2, [3, [4]]], 5])) == [1, 2, 3, 4, 5]

    # generator return value is carried by StopIteration and captured by `yield from`
    def inner():
        yield 1
        return "result"

    def outer(log):
        r = yield from inner()
        log.append(r)

    log: list[str] = []
    assert list(outer(log)) == [1] and log == ["result"]

    # send(): two-way communication (running average coroutine)
    def averager():
        total = count = 0
        avg = None
        while True:
            x = yield avg
            total += x
            count += 1
            avg = total / count

    avg = averager()
    next(avg)  # prime
    assert avg.send(10) == 10 and avg.send(20) == 15


class Range2:
    """Custom iterable whose __iter__ returns a fresh iterator each time (re-iterable)."""

    def __init__(self, n: int):
        self.n = n

    def __iter__(self):
        return Range2Iterator(self.n)


class Range2Iterator:
    """Iterator protocol: __iter__ returns self, __next__ raises StopIteration at end."""

    def __init__(self, n: int):
        self.i, self.n = 0, n

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        self.i += 1
        return self.i - 1


class Tree:
    """Easiest custom iterable: make __iter__ a generator."""

    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

    def __iter__(self):  # in-order traversal
        if self.left:
            yield from self.left
        yield self.val
        if self.right:
            yield from self.right


def demo_iterators():
    r = Range2(3)
    assert list(r) == [0, 1, 2] and list(r) == [0, 1, 2]  # re-iterable
    it = iter(r)
    assert iter(it) is it and next(it) == 0
    t = Tree(2, Tree(1), Tree(3))
    assert list(t) == [1, 2, 3] and 3 in t and max(t) == 3


def demo_lazy_pipeline():
    # Chain generators: nothing is computed until consumed; each stage streams.
    lines = ["10", "x", "25", "", "7", "100"]
    cleaned = (s.strip() for s in lines)
    numeric = (int(s) for s in cleaned if s.isdigit())
    big = (n for n in numeric if n > 8)
    first_two = list(itertools.islice(big, 2))
    assert first_two == [10, 25]  # "7" and "100" were never even processed
    # windowed processing with itertools
    assert [sum(w) for w in itertools.pairwise([1, 2, 3, 4])] == [3, 5, 7]


# WHEN TO USE WHICH
#  - list comprehension: you need the whole result, multiple passes, len(), indexing.
#  - generator expression: single pass, feeding a reducer (sum/any/max/join), huge/infinite data.
#  - generator function: logic too complex for one expression, or stateful/infinite streams.
#  - iterator class: need extra methods/state exposed, or a re-iterable container (__iter__).
#  - plain for loop: side effects (printing, mutation) -- don't use comprehensions for side effects.


if __name__ == "__main__":
    demo_comprehensions()
    demo_generator_expressions()
    demo_generators()
    demo_iterators()
    demo_lazy_pipeline()
    print("08_comprehensions_generators_iterators: all checks passed")

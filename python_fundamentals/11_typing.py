"""11 - Type hints. Mostly for static checkers (mypy/pyright); Python ignores them at runtime.

Python 3.10+: builtin generics (list[int]) and `X | None` unions.
Python 3.12+: `def f[T](...)` and `type Alias = ...` syntax (labeled below).
"""

import sys
from collections.abc import Callable, Iterable, Iterator, Sequence
from typing import Any, Literal, NotRequired, Protocol, Self, TypedDict, TypeVar, get_type_hints, runtime_checkable


# ---------- common hints ----------
def word_lengths(words: list[str]) -> dict[str, int]:
    return {w: len(w) for w in words}


def find(nums: list[int], target: int) -> int | None:  # Optional[int]
    return nums.index(target) if target in nums else None


def apply_all(fns: Iterable[Callable[[int], int]], x: int) -> list[int]:
    return [f(x) for f in fns]  # Callable[[arg types], return type]


def first_two(xs: Sequence[str]) -> tuple[str, str]:  # tuple[X, Y] fixed; tuple[int, ...] variadic
    return xs[0], xs[1]


def count_up(n: int) -> Iterator[int]:  # generators: Iterator[T] (or Generator[Y, S, R])
    yield from range(n)


def demo_common_hints():
    assert word_lengths(["hi"]) == {"hi": 2}
    assert find([1, 2], 2) == 1 and find([1], 9) is None
    assert apply_all([lambda v: v + 1, abs], -3) == [-2, 3]
    assert first_two("abc") == ("a", "b") and list(count_up(2)) == [0, 1]
    # Prefer abstract types for params (Iterable, Sequence, Mapping) and concrete for returns.


# ---------- generics ----------
T = TypeVar("T")  # classic style (works on 3.10+)


def last(xs: Sequence[T]) -> T:
    return xs[-1]


class Stack[U]:  # 3.12+ PEP 695 class generic syntax
    def __init__(self) -> None:
        self.items: list[U] = []

    def push(self, x: U) -> Self:  # Self (3.11+): "an instance of this class", for chaining
        self.items.append(x)
        return self

    def pop(self) -> U:
        return self.items.pop()


def biggest[N: (int, float)](a: N, b: N) -> N:  # 3.12+ function generic w/ constraint
    return a if a > b else b


type Grid = list[list[int]]  # 3.12+ type alias statement (older: Grid: TypeAlias = ...)


def demo_generics():
    assert last([1, 2, 3]) == 3 and last("xy") == "y"
    s = Stack[int]().push(1).push(2)
    assert s.pop() == 2
    assert biggest(3, 5) == 5
    g: Grid = [[0]]
    assert g == [[0]] and Grid.__value__ == list[list[int]]


# ---------- Literal, TypedDict, Protocol ----------
Mode = Literal["r", "w"]


def open_mode(m: Mode) -> str:
    return m  # checker rejects open_mode("x"); runtime does not


class Movie(TypedDict):  # dict with fixed keys/types; at runtime it's a plain dict
    title: str
    year: int
    rating: NotRequired[float]


@runtime_checkable  # lets isinstance() check *method presence* (not signatures)
class SupportsClose(Protocol):
    def close(self) -> None: ...


class File:
    def close(self) -> None:
        pass


def demo_special_forms():
    assert open_mode("r") == "r"
    m: Movie = {"title": "Up", "year": 2009}
    assert type(m) is dict and "rating" not in m
    assert isinstance(File(), SupportsClose) and not isinstance(42, SupportsClose)


# ---------- runtime vs static ----------
def demo_runtime_vs_static():
    def add(a: int, b: int) -> int:
        return a + b

    # Hints are NOT enforced at runtime:
    assert add("a", "b") == "ab"  # type: ignore[arg-type]
    # ...but they ARE stored and introspectable:
    assert add.__annotations__ == {"a": int, "b": int, "return": int}
    assert get_type_hints(word_lengths) == {"words": list[str], "return": dict[str, int]}
    # isinstance works with plain classes / unions of classes, not parameterized generics
    assert isinstance(3, int | str)
    try:
        isinstance([1], list[int])
        raise AssertionError
    except TypeError:
        pass
    # Any opts out of checking; `object` is the safe "anything" (requires narrowing).
    x: Any = 5
    assert x + 1 == 6
    # Narrowing: checkers understand isinstance/None checks
    v: int | None = find([5], 5)
    if v is not None:
        assert v + 1 == 1
    assert sys.version_info >= (3, 12)  # this file uses 3.12 syntax


if __name__ == "__main__":
    demo_common_hints()
    demo_generics()
    demo_special_forms()
    demo_runtime_vs_static()
    print("11_typing: all checks passed")

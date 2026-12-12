"""10 - Classes, dunder methods, dataclasses, Enum, ABC vs Protocol, __slots__.

(OOP *design patterns* live in low_level_design/; this file covers language mechanics.)
"""

from abc import ABC, abstractmethod
from dataclasses import FrozenInstanceError, asdict, dataclass, field
from enum import Enum, IntEnum, auto
from typing import Protocol


class Account:
    bank = "PyBank"  # CLASS attribute: shared by all instances
    _count = 0

    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner  # INSTANCE attribute
        self._balance = balance  # leading _ = "internal" by convention
        Account._count += 1

    @property  # computed / validated attribute access: acct.balance
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("negative balance")
        self._balance = value

    @classmethod  # receives the class; common for alternate constructors
    def from_csv(cls, line: str) -> "Account":
        owner, bal = line.split(",")
        return cls(owner, float(bal))

    @staticmethod  # no self/cls; just namespaced utility
    def valid_owner(name: str) -> bool:
        return name.isalpha()


class Savings(Account):
    def __init__(self, owner: str, balance: float = 0, rate: float = 0.01):
        super().__init__(owner, balance)  # call parent initializer
        self.rate = rate

    def add_interest(self) -> None:
        self.balance = self.balance * (1 + self.rate)


def demo_basics():
    a, b = Account("amy", 10), Account.from_csv("bob,5")
    assert a.bank == b.bank == "PyBank" and b.balance == 5.0
    a.bank = "Other"  # creates an INSTANCE attr that shadows the class attr
    assert a.bank == "Other" and b.bank == "PyBank" and Account.bank == "PyBank"
    try:
        a.balance = -1
        raise AssertionError
    except ValueError:
        pass
    assert Account.valid_owner("amy") and not Account.valid_owner("a1")
    s = Savings("cat", 100, rate=0.5)
    s.add_interest()
    assert s.balance == 150 and isinstance(s, Account) and issubclass(Savings, Account)
    assert Savings.__mro__[1] is Account  # method resolution order


class Matrix:
    """Showcase of common dunder methods."""

    def __init__(self, rows):
        self.rows = [list(r) for r in rows]

    def __repr__(self):  # unambiguous, for developers (used by repr(), debugger)
        return f"Matrix({self.rows!r})"

    def __eq__(self, other):
        return isinstance(other, Matrix) and self.rows == other.rows

    def __hash__(self):  # define with __eq__ if instances should be dict keys
        return hash(tuple(map(tuple, self.rows)))

    def __lt__(self, other):  # enables sorted()/min()/heapq
        return sum(map(sum, self.rows)) < sum(map(sum, other.rows))

    def __len__(self):
        return len(self.rows)

    def __iter__(self):
        return iter(self.rows)

    def __contains__(self, x):
        return any(x in r for r in self.rows)

    def __getitem__(self, idx):  # m[r, c] or m[r]
        if isinstance(idx, tuple):
            r, c = idx
            return self.rows[r][c]
        return self.rows[idx]

    def __add__(self, other):
        return Matrix([[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(self, other)])

    def __call__(self, scale):  # instance is callable
        return Matrix([[x * scale for x in r] for r in self.rows])

    def __bool__(self):
        return bool(self.rows)


class Timer:
    """Context manager via __enter__/__exit__."""

    def __enter__(self):
        self.entered = True
        return self  # bound to `as` target

    def __exit__(self, exc_type, exc, tb):
        self.exited = True
        return False  # don't suppress exceptions


def demo_dunders():
    m = Matrix([[1, 2], [3, 4]])
    assert repr(m) == "Matrix([[1, 2], [3, 4]])"
    assert m == Matrix([[1, 2], [3, 4]]) and len({m, Matrix([[1, 2], [3, 4]])}) == 1
    assert len(m) == 2 and 3 in m and m[1, 0] == 3 and m[0] == [1, 2]
    assert list(m) == [[1, 2], [3, 4]] and (m + m)[1, 1] == 8 and m(10)[0, 1] == 20
    assert min(m, Matrix([[0]])) == Matrix([[0]]) and bool(Matrix([])) is False
    with Timer() as t:
        pass
    assert t.entered and t.exited


@dataclass(order=True)  # generates __init__, __repr__, __eq__, and <,<=,>,>= (field order)
class Job:
    priority: int
    name: str = field(compare=False)  # excluded from ordering/equality
    tags: list[str] = field(default_factory=list)  # NEVER `tags: list = []`


@dataclass(frozen=True, slots=True)  # immutable + hashable; slots (3.10+) saves memory
class Point:
    x: int
    y: int

    def dist2(self) -> int:
        return self.x**2 + self.y**2


def demo_dataclasses():
    j1, j2 = Job(2, "b"), Job(1, "a", ["urgent"])
    assert sorted([j1, j2])[0] is j2 and Job(1, "x") == Job(1, "y")
    assert j1.tags == [] and j1.tags is not Job(3, "c").tags  # fresh list each time
    assert repr(j2) == "Job(priority=1, name='a', tags=['urgent'])"
    assert asdict(j2) == {"priority": 1, "name": "a", "tags": ["urgent"]}
    p = Point(3, 4)
    assert p.dist2() == 25 and {p: "ok"}[Point(3, 4)] == "ok"
    try:
        p.x = 9  # type: ignore[misc]
        raise AssertionError
    except FrozenInstanceError:
        pass


class Color(Enum):
    RED = auto()
    GREEN = auto()


class Dir(IntEnum):  # IntEnum members compare equal to ints
    UP = 0
    DOWN = 1


def demo_enum():
    assert Color.RED.name == "RED" and Color["GREEN"] is Color.GREEN
    assert Color(1) is Color.RED and list(Color) == [Color.RED, Color.GREEN]
    assert Dir.DOWN == 1 and Color.RED != 1


class Shape(ABC):  # nominal: subclasses MUST inherit and implement
    @abstractmethod
    def area(self) -> float: ...


class Square(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        return self.s**2


class HasArea(Protocol):  # structural ("duck typing" checked by type checkers)
    def area(self) -> float: ...


class Circle:  # does NOT inherit anything, yet satisfies HasArea
    def area(self) -> float:
        return 3.0


def total_area(shapes: list[HasArea]) -> float:
    return sum(s.area() for s in shapes)


class Slotted:
    __slots__ = ("a", "b")  # no per-instance __dict__: less memory, no new attrs

    def __init__(self):
        self.a, self.b = 1, 2


def demo_abc_protocol_slots():
    try:
        Shape()  # type: ignore[abstract]
        raise AssertionError
    except TypeError:
        pass
    assert total_area([Square(2), Circle()]) == 7.0
    s = Slotted()
    try:
        s.c = 3  # type: ignore[attr-defined]
        raise AssertionError
    except AttributeError:
        pass
    assert not hasattr(s, "__dict__")


if __name__ == "__main__":
    demo_basics()
    demo_dunders()
    demo_dataclasses()
    demo_enum()
    demo_abc_protocol_slots()
    print("10_classes_and_dataclasses: all checks passed")

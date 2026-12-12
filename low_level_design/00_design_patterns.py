"""
Design patterns that come up in low-level design (LLD) interview rounds.

Each section is a tiny, working example plus a one-line "use when".
Run this file to execute a demo of every pattern (asserts double as docs):

    python 00_design_patterns.py

Pythonic notes:
    - Functions are first-class: many GoF patterns (Strategy, Command) collapse
      into "pass a callable". In an interview, still show the class version
      first (it communicates the design), then mention the lightweight version.
    - Prefer composition over inheritance and small interfaces (ABC/Protocol).
"""

from __future__ import annotations

import threading
from abc import ABC, abstractmethod
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field
from enum import Enum, auto
from functools import wraps
from typing import Protocol, runtime_checkable


# =============================================================================
# Interfaces: ABC vs Protocol
# Use when: you need a contract between components.
#   ABC      -> nominal typing; subclasses must inherit and implement, enforced at
#               instantiation time (TypeError if an abstract method is missing).
#   Protocol -> structural typing ("duck typing" checked by type checkers);
#               anything with the right methods fits, no inheritance needed.
# =============================================================================
class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...


class Square(Shape):
    def __init__(self, side: float) -> None:
        self.side = side

    def area(self) -> float:
        return self.side**2


@runtime_checkable
class SupportsClose(Protocol):
    def close(self) -> None: ...


class FakeConnection:  # no inheritance, still satisfies SupportsClose
    def __init__(self) -> None:
        self.closed = False

    def close(self) -> None:
        self.closed = True


def demo_interfaces() -> None:
    assert Square(3).area() == 9
    try:
        Shape()  # type: ignore[abstract]
        raise AssertionError("abstract class must not instantiate")
    except TypeError:
        pass
    conn = FakeConnection()
    assert isinstance(conn, SupportsClose)  # runtime_checkable: checks method names only
    conn.close()
    assert conn.closed


# =============================================================================
# Composition over inheritance
# Use when: behavior varies along several independent axes; inheritance would
# explode into subclasses (FlyingSwimmingDuck, ...). Inject parts instead.
# =============================================================================
class Engine(Protocol):
    def start(self) -> str: ...


class ElectricEngine:
    def start(self) -> str:
        return "whirr"


class GasEngine:
    def start(self) -> str:
        return "vroom"


class Car:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine  # has-a, swappable at runtime

    def start(self) -> str:
        return f"car goes {self.engine.start()}"


def demo_composition() -> None:
    car = Car(GasEngine())
    assert car.start() == "car goes vroom"
    car.engine = ElectricEngine()
    assert car.start() == "car goes whirr"


# =============================================================================
# Strategy
# Use when: an algorithm should be interchangeable (pricing, eviction,
# rate-limiting, routing) without changing the caller.
# =============================================================================
class PricingStrategy(ABC):
    @abstractmethod
    def price(self, base: float) -> float: ...


class RegularPricing(PricingStrategy):
    def price(self, base: float) -> float:
        return base


class SalePricing(PricingStrategy):
    def __init__(self, percent_off: float) -> None:
        self.percent_off = percent_off

    def price(self, base: float) -> float:
        return base * (1 - self.percent_off / 100)


class Checkout:
    def __init__(self, strategy: PricingStrategy) -> None:
        self.strategy = strategy

    def total(self, prices: list[float]) -> float:
        return sum(self.strategy.price(p) for p in prices)


def demo_strategy() -> None:
    assert Checkout(RegularPricing()).total([10, 20]) == 30
    assert Checkout(SalePricing(50)).total([10, 20]) == 15
    # Pythonic variant: a plain callable is a strategy too.
    half: Callable[[float], float] = lambda p: p / 2
    assert sum(map(half, [10, 20])) == 15


# =============================================================================
# Observer
# Use when: one object's events must notify many decoupled listeners
# (pub/sub, UI updates, "notify me when back in stock").
# =============================================================================
class EventBus:
    def __init__(self) -> None:
        self._subs: dict[str, list[Callable[[object], None]]] = defaultdict(list)

    def subscribe(self, event: str, handler: Callable[[object], None]) -> Callable[[], None]:
        self._subs[event].append(handler)
        return lambda: self._subs[event].remove(handler)  # unsubscribe handle

    def publish(self, event: str, payload: object) -> None:
        for handler in list(self._subs[event]):  # copy: handlers may unsubscribe
            handler(payload)


def demo_observer() -> None:
    bus = EventBus()
    got: list[object] = []
    unsubscribe = bus.subscribe("stock", got.append)
    bus.publish("stock", "apple back in stock")
    unsubscribe()
    bus.publish("stock", "ignored")
    assert got == ["apple back in stock"]


# =============================================================================
# Factory (simple factory / registry)
# Use when: creation logic depends on input (type string, config) and callers
# should not know concrete classes. A registry dict keeps it open for extension.
# =============================================================================
class Notifier(ABC):
    @abstractmethod
    def send(self, msg: str) -> str: ...


class EmailNotifier(Notifier):
    def send(self, msg: str) -> str:
        return f"email:{msg}"


class SmsNotifier(Notifier):
    def send(self, msg: str) -> str:
        return f"sms:{msg}"


class NotifierFactory:
    _registry: dict[str, type[Notifier]] = {"email": EmailNotifier, "sms": SmsNotifier}

    @classmethod
    def register(cls, kind: str, klass: type[Notifier]) -> None:
        cls._registry[kind] = klass

    @classmethod
    def create(cls, kind: str) -> Notifier:
        try:
            return cls._registry[kind]()
        except KeyError:
            raise ValueError(f"unknown notifier {kind!r}") from None


def demo_factory() -> None:
    assert NotifierFactory.create("sms").send("hi") == "sms:hi"
    try:
        NotifierFactory.create("pigeon")
        raise AssertionError
    except ValueError:
        pass


# =============================================================================
# Singleton
# Use when: exactly one shared instance must exist (config, registry, pool).
# In Python, a module-level instance is usually better: modules are imported
# once and cached in sys.modules, so `from config import settings` already IS a
# singleton -- simpler, testable (just replace/monkeypatch it), no metaclass
# magic. Singletons are global state: they hide dependencies and hurt tests, so
# prefer dependency injection and mention that tradeoff in interviews.
# =============================================================================
class SingletonMeta(type):
    _instances: dict[type, object] = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):  # type: ignore[no-untyped-def]
        with SingletonMeta._lock:  # thread-safe lazy init
            if cls not in SingletonMeta._instances:
                SingletonMeta._instances[cls] = super().__call__(*args, **kwargs)
        return SingletonMeta._instances[cls]


class AppConfig(metaclass=SingletonMeta):
    def __init__(self) -> None:
        self.values: dict[str, str] = {}


class _Settings:
    def __init__(self) -> None:
        self.debug = False


settings = _Settings()  # the Pythonic singleton: import this instance


def demo_singleton() -> None:
    a, b = AppConfig(), AppConfig()
    a.values["env"] = "prod"
    assert a is b and b.values["env"] == "prod"
    settings.debug = True
    assert settings.debug


# =============================================================================
# Builder
# Use when: an object has many optional parts / validation, and a long
# constructor would be unreadable. (In Python, keyword args + dataclass defaults
# often suffice; a builder shines for step-by-step construction + validation.)
# =============================================================================
@dataclass(frozen=True)
class HttpRequest:
    method: str
    url: str
    headers: dict[str, str]
    body: str | None


class HttpRequestBuilder:
    def __init__(self, url: str) -> None:
        self._url = url
        self._method = "GET"
        self._headers: dict[str, str] = {}
        self._body: str | None = None

    def method(self, m: str) -> HttpRequestBuilder:
        self._method = m.upper()
        return self

    def header(self, k: str, v: str) -> HttpRequestBuilder:
        self._headers[k] = v
        return self

    def body(self, b: str) -> HttpRequestBuilder:
        self._body = b
        return self

    def build(self) -> HttpRequest:
        if self._method == "GET" and self._body is not None:
            raise ValueError("GET cannot have a body")
        return HttpRequest(self._method, self._url, dict(self._headers), self._body)


def demo_builder() -> None:
    req = HttpRequestBuilder("/items").method("post").header("X", "1").body("{}").build()
    assert req.method == "POST" and req.headers == {"X": "1"} and req.body == "{}"
    try:
        HttpRequestBuilder("/x").body("oops").build()
        raise AssertionError
    except ValueError:
        pass


# =============================================================================
# State
# Use when: behavior depends on a mode and transitions are explicit (vending
# machine, ATM, order lifecycle, TCP connection). Each state is a class; the
# context delegates to the current state, replacing big if/elif chains.
# =============================================================================
class DoorState(ABC):
    @abstractmethod
    def open(self, door: Door) -> None: ...

    @abstractmethod
    def close(self, door: Door) -> None: ...

    @abstractmethod
    def lock(self, door: Door) -> None: ...


class Closed(DoorState):
    def open(self, door: Door) -> None:
        door.state = Opened()

    def close(self, door: Door) -> None:
        pass  # idempotent

    def lock(self, door: Door) -> None:
        door.state = Locked()


class Opened(DoorState):
    def open(self, door: Door) -> None:
        pass

    def close(self, door: Door) -> None:
        door.state = Closed()

    def lock(self, door: Door) -> None:
        raise RuntimeError("close the door first")


class Locked(DoorState):
    def open(self, door: Door) -> None:
        raise RuntimeError("door is locked")

    def close(self, door: Door) -> None:
        pass

    def lock(self, door: Door) -> None:
        pass


class Door:
    def __init__(self) -> None:
        self.state: DoorState = Closed()

    def open(self) -> None:
        self.state.open(self)

    def close(self) -> None:
        self.state.close(self)

    def lock(self) -> None:
        self.state.lock(self)


def demo_state() -> None:
    d = Door()
    d.open()
    assert isinstance(d.state, Opened)
    try:
        d.lock()
        raise AssertionError
    except RuntimeError:
        pass
    d.close()
    d.lock()
    assert isinstance(d.state, Locked)


# =============================================================================
# Decorator
# Use when: adding responsibilities (logging, caching, retries, auth) around an
# object/function without modifying it. Two flavors: the GoF object wrapper
# (same interface, wraps another instance) and Python's @decorator syntax.
# =============================================================================
class DataSource(Protocol):
    def read(self) -> str: ...


class StringSource:
    def __init__(self, data: str) -> None:
        self.data = data

    def read(self) -> str:
        return self.data


class UpperCaseDecorator:  # same interface, wraps another DataSource
    def __init__(self, inner: DataSource) -> None:
        self.inner = inner

    def read(self) -> str:
        return self.inner.read().upper()


def count_calls(fn: Callable[..., int]) -> Callable[..., int]:
    @wraps(fn)
    def wrapper(*args: object, **kwargs: object) -> int:
        wrapper.calls += 1  # type: ignore[attr-defined]
        return fn(*args, **kwargs)

    wrapper.calls = 0  # type: ignore[attr-defined]
    return wrapper


@count_calls
def add(a: int, b: int) -> int:
    return a + b


def demo_decorator() -> None:
    assert UpperCaseDecorator(StringSource("hi")).read() == "HI"
    add(1, 2)
    add(3, 4)
    assert add.calls == 2 and add.__name__ == "add"  # type: ignore[attr-defined]


# =============================================================================
# Adapter
# Use when: you must use a class whose interface doesn't match what your code
# expects (third-party SDK, legacy API). Wrap it to translate calls.
# =============================================================================
class PaymentGateway(Protocol):
    def pay(self, amount_cents: int) -> bool: ...


class LegacyPayPal:  # third-party: different method name and units
    def make_payment(self, dollars: float) -> str:
        return "OK" if dollars > 0 else "FAIL"


class PayPalAdapter:
    def __init__(self, legacy: LegacyPayPal) -> None:
        self.legacy = legacy

    def pay(self, amount_cents: int) -> bool:
        return self.legacy.make_payment(amount_cents / 100) == "OK"


def demo_adapter() -> None:
    gateway: PaymentGateway = PayPalAdapter(LegacyPayPal())
    assert gateway.pay(500) is True
    assert gateway.pay(0) is False


# =============================================================================
# Command
# Use when: you need to queue, log, schedule, or undo operations. Each request
# becomes an object with execute()/undo().
# =============================================================================
class Command(ABC):
    @abstractmethod
    def execute(self) -> None: ...

    @abstractmethod
    def undo(self) -> None: ...


@dataclass
class TextDoc:
    text: str = ""


@dataclass
class AppendCommand(Command):
    doc: TextDoc
    suffix: str

    def execute(self) -> None:
        self.doc.text += self.suffix

    def undo(self) -> None:
        self.doc.text = self.doc.text[: -len(self.suffix)]


@dataclass
class Editor:
    history: list[Command] = field(default_factory=list)

    def run(self, cmd: Command) -> None:
        cmd.execute()
        self.history.append(cmd)

    def undo(self) -> None:
        if self.history:
            self.history.pop().undo()


def demo_command() -> None:
    doc, ed = TextDoc(), Editor()
    ed.run(AppendCommand(doc, "hello"))
    ed.run(AppendCommand(doc, " world"))
    ed.undo()
    assert doc.text == "hello"


# =============================================================================
# Chain of Responsibility
# Use when: a request should pass through a sequence of handlers, each of which
# may handle it, modify it, or pass it on (middleware, validation, approvals,
# discount rules, support escalation).
# =============================================================================
class Handler(ABC):
    def __init__(self) -> None:
        self._next: Handler | None = None

    def set_next(self, nxt: Handler) -> Handler:
        self._next = nxt
        return nxt  # allows a.set_next(b).set_next(c)

    def handle(self, amount: int) -> str:
        if self._next is None:
            return "rejected"
        return self._next.handle(amount)


class TeamLead(Handler):
    def handle(self, amount: int) -> str:
        return "team lead" if amount <= 1_000 else super().handle(amount)


class Manager(Handler):
    def handle(self, amount: int) -> str:
        return "manager" if amount <= 10_000 else super().handle(amount)


class Director(Handler):
    def handle(self, amount: int) -> str:
        return "director" if amount <= 100_000 else super().handle(amount)


def demo_chain() -> None:
    chain = TeamLead()
    chain.set_next(Manager()).set_next(Director())
    assert chain.handle(500) == "team lead"
    assert chain.handle(5_000) == "manager"
    assert chain.handle(50_000) == "director"
    assert chain.handle(10**9) == "rejected"


# =============================================================================
# Bonus: enum-driven state tables (often enough instead of full State pattern)
# =============================================================================
class OrderStatus(Enum):
    CREATED = auto()
    PAID = auto()
    SHIPPED = auto()
    CANCELLED = auto()


ALLOWED: dict[OrderStatus, set[OrderStatus]] = {
    OrderStatus.CREATED: {OrderStatus.PAID, OrderStatus.CANCELLED},
    OrderStatus.PAID: {OrderStatus.SHIPPED, OrderStatus.CANCELLED},
    OrderStatus.SHIPPED: set(),
    OrderStatus.CANCELLED: set(),
}


def transition(cur: OrderStatus, nxt: OrderStatus) -> OrderStatus:
    if nxt not in ALLOWED[cur]:
        raise ValueError(f"{cur.name} -> {nxt.name} not allowed")
    return nxt


def demo_state_table() -> None:
    s = transition(OrderStatus.CREATED, OrderStatus.PAID)
    s = transition(s, OrderStatus.SHIPPED)
    try:
        transition(s, OrderStatus.CANCELLED)
        raise AssertionError
    except ValueError:
        pass


if __name__ == "__main__":
    demos = [
        demo_interfaces,
        demo_composition,
        demo_strategy,
        demo_observer,
        demo_factory,
        demo_singleton,
        demo_builder,
        demo_state,
        demo_decorator,
        demo_adapter,
        demo_command,
        demo_chain,
        demo_state_table,
    ]
    for demo in demos:
        demo()
        print(f"ok  {demo.__name__}")
    print("all pattern demos passed")

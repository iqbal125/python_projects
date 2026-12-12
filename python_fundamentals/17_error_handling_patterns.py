"""17 - Error handling PATTERNS (beyond the syntax).

12_exceptions_and_context_managers.py covers the mechanics (try/except/else/finally,
custom exceptions, context managers). This file covers how to USE them well:

    1.  Catch narrow, at the right layer
    2.  Exception hierarchy for an app/library
    3.  Translate errors at boundaries (`raise ... from`)
    4.  Re-raise correctly (bare `raise`, add_note)
    5.  Logging exceptions (logger.exception, log OR raise, not both)
    6.  Guard clauses / validate early
    7.  Collect all validation errors, then raise once
    8.  Retry with exponential backoff (only transient errors)
    9.  Fallbacks and defaults
    10. Result-style return values (errors as values)
    11. ExceptionGroup + except* (3.11+)
    12. Async error handling (gather, TaskGroup, timeouts)
    13. Cleanup guarantees (finally / ExitStack / rollback)
    14. Assertions vs exceptions, and anti-patterns to avoid

Run: python 17_error_handling_patterns.py
"""

from __future__ import annotations

import asyncio
import functools
import json
import logging
import random
import sys
import time
from collections.abc import Callable
from contextlib import ExitStack, contextmanager
from dataclasses import dataclass
from typing import Generic, TypeVar

logging.basicConfig(level=logging.CRITICAL)  # keep demo output quiet
log = logging.getLogger("demo")


# --------------------------------------------------------------------------- 1
# Catch NARROW exceptions, where you can actually do something about them.
def parse_port(raw: str, default: int = 8080) -> int:
    try:
        port = int(raw)
    except ValueError:  # only the error we expect; a TypeError (bug) still surfaces
        return default
    if not 0 < port < 65536:
        raise ValueError(f"port out of range: {port}")
    return port


def demo_catch_narrow():
    assert parse_port("443") == 443
    assert parse_port("abc") == 8080
    try:
        parse_port(None)  # type: ignore[arg-type]  -> TypeError is a bug, not handled
    except TypeError:
        pass
    else:
        raise AssertionError("TypeError should propagate")
    # Keep the try block SMALL: only wrap the line that can raise what you catch.


# --------------------------------------------------------------------------- 2
# One base class per app/library so callers can catch "anything from us" OR a
# specific case. Carry structured data, not just a message.
class AppError(Exception):
    """Base for all errors raised by this app."""

    status_code = 500


class NotFoundError(AppError):
    status_code = 404

    def __init__(self, resource: str, key: object):
        super().__init__(f"{resource} {key!r} not found")
        self.resource, self.key = resource, key


class ConflictError(AppError):
    status_code = 409


class UpstreamError(AppError):
    status_code = 502

    def __init__(self, service: str, detail: str):
        super().__init__(f"{service}: {detail}")
        self.service = service


def demo_hierarchy():
    try:
        raise NotFoundError("user", 42)
    except AppError as e:  # catch the family
        assert isinstance(e, NotFoundError)
        assert e.status_code == 404 and e.key == 42
        assert str(e) == "user 42 not found"


# --------------------------------------------------------------------------- 3
# Translate low-level errors into domain errors at layer boundaries.
# `raise X from e` keeps the original as __cause__ (shows "direct cause" traceback).
class ConfigError(AppError):
    pass


def load_config(text: str) -> dict:
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ConfigError(f"invalid config JSON at line {e.lineno}") from e
    if "name" not in data:
        raise ConfigError("missing 'name'")  # no underlying cause
    return data


def demo_translate():
    try:
        load_config("{bad json")
    except ConfigError as e:
        assert isinstance(e.__cause__, json.JSONDecodeError)  # original preserved
    # `raise X from None` hides the cause when it's pure noise (e.g. KeyError -> nicer error)
    try:
        try:
            {}["k"]
        except KeyError:
            raise NotFoundError("setting", "k") from None
    except NotFoundError as e:
        assert e.__cause__ is None and e.__suppress_context__


# --------------------------------------------------------------------------- 4
# Re-raise with bare `raise` (keeps the original traceback). Add context with add_note (3.11+).
def process_row(i: int, row: str) -> int:
    try:
        return int(row)
    except ValueError as e:
        if sys.version_info >= (3, 11):
            e.add_note(f"while processing row {i}")
        raise  # NOT `raise e` (that's fine too in py3, but bare raise is the idiom)


def demo_reraise():
    try:
        process_row(7, "x")
    except ValueError as e:
        if sys.version_info >= (3, 11):
            assert "while processing row 7" in e.__notes__


# --------------------------------------------------------------------------- 5
# Logging: logger.exception() inside except logs message + traceback at ERROR.
# Rule: handle it (log + recover) OR raise it — doing both duplicates logs upstream.
def safe_divide(a: float, b: float) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        log.exception("division failed a=%s b=%s", a, b)  # includes traceback
        return None


def demo_logging():
    assert safe_divide(1, 0) is None
    assert safe_divide(6, 3) == 2


# --------------------------------------------------------------------------- 6
# Guard clauses: validate inputs up front, fail fast, keep the happy path un-nested.
def withdraw(balance: int, amount: int) -> int:
    if not isinstance(amount, int):
        raise TypeError("amount must be int")
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise ConflictError("insufficient funds")
    return balance - amount  # happy path, no nesting


def demo_guard_clauses():
    assert withdraw(100, 30) == 70
    for bad, exc in [(0, ValueError), (500, ConflictError), (1.5, TypeError)]:
        try:
            withdraw(100, bad)  # type: ignore[arg-type]
        except exc:
            pass
        else:
            raise AssertionError(f"expected {exc.__name__}")


# --------------------------------------------------------------------------- 7
# Collect ALL validation errors and report them together (better UX than one at a time).
class ValidationError(AppError):
    status_code = 422

    def __init__(self, errors: dict[str, str]):
        super().__init__("; ".join(f"{k}: {v}" for k, v in errors.items()))
        self.errors = errors


def validate_user(data: dict) -> dict:
    errors: dict[str, str] = {}
    if not data.get("name"):
        errors["name"] = "required"
    if "@" not in data.get("email", ""):
        errors["email"] = "invalid"
    if not isinstance(data.get("age"), int) or data["age"] < 0:
        errors["age"] = "must be a non-negative int"
    if errors:
        raise ValidationError(errors)
    return data


def demo_collect_errors():
    try:
        validate_user({"email": "nope", "age": -1})
    except ValidationError as e:
        assert set(e.errors) == {"name", "email", "age"}
    assert validate_user({"name": "a", "email": "a@b.c", "age": 3})["name"] == "a"


# --------------------------------------------------------------------------- 8
# Retry with exponential backoff + jitter. Only retry TRANSIENT errors
# (timeouts, connection resets, 5xx/429) and only idempotent operations.
class TransientError(Exception):
    pass


def retry(
    *,
    attempts: int = 3,
    on: tuple[type[BaseException], ...] = (TransientError,),
    base_delay: float = 0.1,
    max_delay: float = 2.0,
    sleep: Callable[[float], None] = time.sleep,  # injectable for tests
):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return fn(*args, **kwargs)
                except on:
                    if attempt == attempts:
                        raise  # out of attempts: surface the last error
                    delay = min(max_delay, base_delay * 2 ** (attempt - 1))
                    sleep(random.uniform(0, delay))  # "full jitter"
            raise AssertionError("unreachable")

        return wrapper

    return decorator


def demo_retry():
    calls = {"n": 0}
    sleeps: list[float] = []

    @retry(attempts=4, sleep=sleeps.append)
    def flaky() -> str:
        calls["n"] += 1
        if calls["n"] < 3:
            raise TransientError("try again")
        return "ok"

    assert flaky() == "ok" and calls["n"] == 3 and len(sleeps) == 2

    @retry(attempts=3, sleep=lambda s: None)
    def broken() -> None:
        raise ValueError("bug")  # not in `on` -> no retry

    try:
        broken()
    except ValueError:
        pass


# --------------------------------------------------------------------------- 9
# Fallbacks: try sources in order; degrade gracefully instead of failing the request.
def get_price(item: str, sources: list[Callable[[str], float]], default: float | None = None) -> float:
    errors: list[Exception] = []
    for source in sources:
        try:
            return source(item)
        except (KeyError, TransientError) as e:
            errors.append(e)
    if default is not None:
        return default
    raise NotFoundError("price", item) from (errors[-1] if errors else None)


def demo_fallbacks():
    def cache(item: str) -> float:
        raise KeyError(item)

    def db(item: str) -> float:
        return {"apple": 1.5}[item]

    assert get_price("apple", [cache, db]) == 1.5
    assert get_price("kiwi", [cache, db], default=0.0) == 0.0
    # dict.get / getattr(obj, name, default) / next(iter, default) are built-in fallbacks
    assert next((x for x in [] if x), "none") == "none"


# --------------------------------------------------------------------------- 10
# Errors as values: useful when failure is EXPECTED and common (parsing, batch jobs)
# and you want to keep going. Exceptions remain the default in Python.
T = TypeVar("T")


@dataclass(frozen=True)
class Ok(Generic[T]):
    value: T


@dataclass(frozen=True)
class Err:
    error: str


Result = Ok[T] | Err  # type alias


def parse_int(s: str) -> Ok[int] | Err:
    try:
        return Ok(int(s))
    except ValueError:
        return Err(f"not an int: {s!r}")


def demo_result_values():
    results = [parse_int(s) for s in ["1", "x", "3"]]
    good = [r.value for r in results if isinstance(r, Ok)]
    bad = [r.error for r in results if isinstance(r, Err)]
    assert good == [1, 3] and bad == ["not an int: 'x'"]
    match parse_int("42"):  # structural pattern matching reads nicely here
        case Ok(value=v):
            assert v == 42
        case Err(error=msg):
            raise AssertionError(msg)


# --------------------------------------------------------------------------- 11
# ExceptionGroup + except* (3.11+): raise several unrelated errors at once,
# handle each type separately. TaskGroup raises these.
def demo_exception_groups():
    if sys.version_info < (3, 11):
        return
    code = """
def run_all(jobs):
    errors = []
    for job in jobs:
        try:
            job()
        except Exception as e:
            errors.append(e)
    if errors:
        raise ExceptionGroup("some jobs failed", errors)

def boom_value(): raise ValueError("v")
def boom_key(): raise KeyError("k")
def fine(): pass

seen = []
try:
    run_all([boom_value, fine, boom_key, boom_value])
except* ValueError as eg:
    seen.append(("value", len(eg.exceptions)))
except* KeyError as eg:
    seen.append(("key", len(eg.exceptions)))
assert seen == [("value", 2), ("key", 1)], seen
"""
    exec(code, {})  # exec so this file still *parses* on <3.11


# --------------------------------------------------------------------------- 12
# Async: gather(return_exceptions=True) for partial results; TaskGroup (3.11+)
# cancels siblings on first failure; asyncio.timeout for deadlines.
async def fetch(i: int) -> int:
    await asyncio.sleep(0.01)
    if i == 2:
        raise TransientError(f"job {i} failed")
    return i * 10


async def demo_async_errors_impl():
    # partial results: exceptions come back as values instead of raising
    results = await asyncio.gather(*(fetch(i) for i in range(4)), return_exceptions=True)
    ok = [r for r in results if not isinstance(r, BaseException)]
    failed = [r for r in results if isinstance(r, BaseException)]
    assert ok == [0, 10, 30] and len(failed) == 1

    # all-or-nothing: TaskGroup cancels the rest and raises an ExceptionGroup
    if sys.version_info >= (3, 11):
        try:
            async with asyncio.TaskGroup() as tg:
                for i in range(4):
                    tg.create_task(fetch(i))
        except BaseExceptionGroup as eg:  # noqa: F821 (builtin on 3.11+)
            assert eg.subgroup(TransientError) is not None

    # timeouts -> TimeoutError; translate at the boundary
    async def slow():
        await asyncio.sleep(1)

    try:
        await asyncio.wait_for(slow(), timeout=0.01)  # or `async with asyncio.timeout(0.01)` (3.11+)
    except TimeoutError:
        pass
    else:
        raise AssertionError("should time out")


def demo_async_errors():
    asyncio.run(demo_async_errors_impl())


# --------------------------------------------------------------------------- 13
# Cleanup guarantees: finally / context managers; rollback on failure.
class FakeTx:
    def __init__(self):
        self.state = "open"

    def commit(self):
        self.state = "committed"

    def rollback(self):
        self.state = "rolled_back"


@contextmanager
def transaction(tx: FakeTx):
    try:
        yield tx
    except Exception:
        tx.rollback()
        raise  # never swallow inside a resource manager
    else:
        tx.commit()


def demo_cleanup():
    tx = FakeTx()
    with transaction(tx):
        pass
    assert tx.state == "committed"

    tx = FakeTx()
    try:
        with transaction(tx):
            raise ConflictError("dup key")
    except ConflictError:
        pass
    assert tx.state == "rolled_back"

    # ExitStack: a variable number of resources, all cleaned up even if one fails
    closed: list[str] = []

    @contextmanager
    def resource(name: str):
        try:
            yield name
        finally:
            closed.append(name)

    try:
        with ExitStack() as stack:
            for n in ["a", "b", "c"]:
                stack.enter_context(resource(n))
            raise RuntimeError("fail mid-way")
    except RuntimeError:
        pass
    assert closed == ["c", "b", "a"]  # LIFO cleanup


# --------------------------------------------------------------------------- 14
# Assertions are for INTERNAL invariants (stripped by `python -O`);
# exceptions are for invalid input / runtime conditions.
#
# Anti-patterns:
#   except:                      -> catches KeyboardInterrupt/SystemExit too. Use `except Exception`.
#   except Exception: pass       -> silently hides bugs. At minimum log it.
#   giant try blocks             -> you can't tell which line failed / what you're handling.
#   return in finally            -> swallows the in-flight exception (SyntaxWarning in 3.14).
#   raise Exception("...")       -> too generic to catch selectively; use a specific/custom type.
#   using exceptions for normal control flow in hot loops (prefer dict.get, `in`, etc.)
#   catching to re-raise a *new* error without `from e` -> loses the root cause.
def demo_anti_patterns():
    def swallow():
        try:
            raise ValueError("lost")
        except Exception:
            pass  # BAD: caller never learns about it
        return "looks fine"

    assert swallow() == "looks fine"

    # `except Exception` does NOT catch KeyboardInterrupt / SystemExit (they're BaseException)
    assert not issubclass(KeyboardInterrupt, Exception)
    assert issubclass(KeyboardInterrupt, BaseException)


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    demo_catch_narrow()
    demo_hierarchy()
    demo_translate()
    demo_reraise()
    demo_logging()
    demo_guard_clauses()
    demo_collect_errors()
    demo_retry()
    demo_fallbacks()
    demo_result_values()
    demo_exception_groups()
    demo_async_errors()
    demo_cleanup()
    demo_anti_patterns()
    print("17_error_handling_patterns: all checks passed")

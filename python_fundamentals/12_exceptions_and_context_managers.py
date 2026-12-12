"""12 - Exceptions and context managers."""

import contextlib
import os
from contextlib import ExitStack, contextmanager, suppress


def demo_try_flow():
    log = []

    def run(x):
        try:
            log.append("try")
            result = 10 / x
        except ZeroDivisionError as e:  # catch specific exceptions, not bare except
            log.append(f"except:{type(e).__name__}")
            return None
        else:  # runs only if NO exception; keeps the try block minimal
            log.append("else")
            return result
        finally:  # ALWAYS runs (even on return/raise) -> cleanup
            log.append("finally")

    assert run(2) == 5 and log == ["try", "else", "finally"]
    log.clear()
    assert run(0) is None and log == ["try", "except:ZeroDivisionError", "finally"]

    # multiple exception types
    def parse(s):
        try:
            return int(s)
        except (ValueError, TypeError):
            return -1

    assert parse("x") == -1 and parse(None) == -1 and parse("7") == 7


class AppError(Exception):
    """Base for this app's errors -> callers can catch one type."""


class NotFoundError(AppError):
    def __init__(self, key: str):
        super().__init__(f"missing key: {key}")
        self.key = key


class ValidationError(AppError):
    pass


def demo_custom_and_raise():
    db = {"a": 1}

    def get(key):
        if key not in db:
            raise NotFoundError(key)
        return db[key]

    try:
        get("z")
    except AppError as e:  # catches subclasses too
        assert isinstance(e, NotFoundError) and e.key == "z" and str(e) == "missing key: z"

    # raise ... from: chain a low-level cause onto a domain error
    def load(s):
        try:
            return int(s)
        except ValueError as e:
            raise ValidationError(f"bad int {s!r}") from e

    try:
        load("x")
    except ValidationError as e:
        assert isinstance(e.__cause__, ValueError)

    # bare `raise` re-raises the current exception (after logging, etc.)
    try:
        try:
            {}["k"]
        except KeyError:
            raise
    except KeyError as e:
        assert e.args == ("k",)

    # ExceptionGroup / except* (3.11+): handle several errors at once
    try:
        raise ExceptionGroup("many", [ValueError(1), TypeError(2)])
    except* ValueError as eg:
        assert len(eg.exceptions) == 1
    except* TypeError:
        pass


@contextmanager
def tag(log, name):
    """Generator-based context manager: code before yield = __enter__, after = __exit__."""
    log.append(f"<{name}>")
    try:
        yield name.upper()  # value bound by `as`
    finally:  # ensures cleanup even if the body raises
        log.append(f"</{name}>")


@contextmanager
def temp_env(key, value):
    old = os.environ.get(key)
    os.environ[key] = value
    try:
        yield
    finally:
        if old is None:
            del os.environ[key]
        else:
            os.environ[key] = old


def demo_context_managers():
    log = []
    with tag(log, "b") as t:
        log.append(t)
    assert log == ["<b>", "B", "</b>"]
    log.clear()
    with suppress(RuntimeError):
        with tag(log, "i"):
            raise RuntimeError
    assert log == ["<i>", "</i>"]  # cleanup ran despite the exception

    with temp_env("PYFUND_DEMO", "1"):
        assert os.environ["PYFUND_DEMO"] == "1"
    assert "PYFUND_DEMO" not in os.environ

    # suppress: concise "ignore this exception"
    d = {}
    with suppress(KeyError):
        del d["missing"]

    # ExitStack: enter a dynamic number of context managers; all exit in reverse order
    log.clear()
    with ExitStack() as stack:
        for n in ["x", "y", "z"]:
            stack.enter_context(tag(log, n))
        stack.callback(log.append, "callback")
    assert log == ["<x>", "<y>", "<z>", "callback", "</z>", "</y>", "</x>"]

    # multiple managers in one with (parenthesized form 3.10+)
    log.clear()
    with (tag(log, "a"), tag(log, "b")):
        pass
    assert log == ["<a>", "<b>", "</b>", "</a>"]
    assert contextlib.nullcontext(5).__enter__() == 5  # placeholder manager


def demo_eafp_vs_lbyl():
    d = {"a": 1}
    # LBYL (Look Before You Leap): check first
    val = d["b"] if "b" in d else 0
    # EAFP (Easier to Ask Forgiveness than Permission): try, handle failure -- Pythonic,
    # avoids race conditions (e.g. file deleted between exists() and open()).
    try:
        val2 = d["b"]
    except KeyError:
        val2 = 0
    assert val == val2 == 0
    # Often a built-in removes the need for either: d.get("b", 0)
    assert d.get("b", 0) == 0
    # Exceptions are cheap-ish when not raised; avoid using them for hot-path control flow.


if __name__ == "__main__":
    demo_try_flow()
    demo_custom_and_raise()
    demo_context_managers()
    demo_eafp_vs_lbyl()
    print("12_exceptions_and_context_managers: all checks passed")

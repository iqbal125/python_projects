"""09 - Functions: parameters, closures, decorators, lambdas."""

import functools
import time


def demo_args_kwargs():
    def f(a, b=2, *args, **kwargs):
        return a, b, args, kwargs

    assert f(1) == (1, 2, (), {})
    assert f(1, 3, 4, 5, x=6) == (1, 3, (4, 5), {"x": 6})
    # unpack at call site
    nums, opts = [1, 2, 3], {"x": 9}
    assert f(*nums, **opts) == (1, 2, (3,), {"x": 9})

    # keyword-only (after * or *args) and positional-only (before /, 3.8+)
    def g(pos_only, /, normal, *, kw_only):
        return pos_only + normal + kw_only

    assert g(1, 2, kw_only=3) == 6 and g(1, normal=2, kw_only=3) == 6
    for bad in (lambda: g(1, 2, 3), lambda: g(pos_only=1, normal=2, kw_only=3)):
        try:
            bad()
            raise AssertionError
        except TypeError:
            pass


def demo_default_arg_gotcha():
    # Defaults are evaluated ONCE at def time -> a mutable default is shared.
    def bad_append(x, acc=[]):
        acc.append(x)
        return acc

    assert bad_append(1) == [1]
    assert bad_append(2) == [1, 2]  # surprise!

    def good_append(x, acc=None):
        if acc is None:
            acc = []
        acc.append(x)
        return acc

    assert good_append(1) == [1] and good_append(2) == [2]


def demo_closures():
    def make_counter():
        count = 0

        def inc():
            nonlocal count  # rebind enclosing variable (without it: UnboundLocalError)
            count += 1
            return count

        return inc

    c1, c2 = make_counter(), make_counter()
    assert (c1(), c1(), c2()) == (1, 2, 1)  # independent captured state
    assert c1.__closure__ is not None

    def multiplier(k):
        return lambda x: x * k

    assert multiplier(3)(5) == 15

    # Mutating (not rebinding) a captured container doesn't need nonlocal
    def outer():
        seen = []

        def visit(x):
            seen.append(x)

        visit(1)
        visit(2)
        return seen

    assert outer() == [1, 2]


def demo_late_binding_gotcha():
    # Closures capture VARIABLES, not values: all lambdas see the final i.
    fns = [lambda: i for i in range(3)]
    assert [f() for f in fns] == [2, 2, 2]
    # Fix 1: bind the current value as a default argument
    fns = [lambda i=i: i for i in range(3)]
    assert [f() for f in fns] == [0, 1, 2]
    # Fix 2: functools.partial
    fns = [functools.partial(lambda i: i, i) for i in range(3)]
    assert [f() for f in fns] == [0, 1, 2]


# ---------- decorators ----------
def timed(fn):
    """Simple decorator: wrap fn, record elapsed time. @wraps keeps name/doc."""

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            wrapper.last_elapsed = time.perf_counter() - start

    wrapper.last_elapsed = 0.0
    return wrapper


def retry(times: int, exceptions=(Exception,)):
    """Decorator WITH arguments = a function that returns a decorator."""

    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
        return wrapper

    return decorator


def memo(fn):
    """Hand-rolled memoization (use functools.cache in practice)."""
    store = {}

    @functools.wraps(fn)
    def wrapper(*args):
        if args not in store:
            store[args] = fn(*args)
        return store[args]

    wrapper.store = store
    return wrapper


def demo_decorators():
    @timed
    def work(n):
        """Sum to n."""
        return sum(range(n))

    assert work(1000) == 499500 and work.last_elapsed >= 0
    assert work.__name__ == "work" and work.__doc__ == "Sum to n."

    attempts = []

    @retry(times=3, exceptions=(ValueError,))
    def flaky():
        attempts.append(1)
        if len(attempts) < 3:
            raise ValueError("not yet")
        return "ok"

    assert flaky() == "ok" and len(attempts) == 3

    @memo
    def grid_paths(r, c):
        if r == 0 or c == 0:
            return 1
        return grid_paths(r - 1, c) + grid_paths(r, c - 1)

    assert grid_paths(16, 16) == 601080390
    assert (16, 16) in grid_paths.store

    # stacking: applied bottom-up -> timed(memo(f))
    @timed
    @memo
    def sq(x):
        return x * x

    assert sq(4) == 16 and sq.__wrapped__.__wrapped__(5) == 25

    # decorator syntax is just sugar for f = deco(f)
    def plain(x):
        return x + 1

    plain = timed(plain)
    assert plain(1) == 2


def demo_lambdas():
    # Lambdas: single expression, best as short key/callback functions.
    pts = [(1, 5), (3, 1), (2, 3)]
    assert sorted(pts, key=lambda p: p[1]) == [(3, 1), (2, 3), (1, 5)]
    assert max(pts, key=lambda p: p[0] ** 2 + p[1] ** 2) == (1, 5)
    ops = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b}
    assert ops["*"](3, 4) == 12  # dispatch table (e.g. RPN evaluator)
    # Prefer operator.itemgetter/attrgetter for speed/readability in keys
    from operator import itemgetter
    assert sorted(pts, key=itemgetter(1, 0)) == sorted(pts, key=lambda p: (p[1], p[0]))
    # Don't assign lambdas to names (PEP 8) -- use def for a named function.


def demo_first_class():
    def apply(fn, *args):
        return fn(*args)

    assert apply(max, 3, 7) == 7
    assert callable(apply) and apply.__name__ == "apply"
    # function attributes and introspection
    def annotated(x: int, y: str = "a") -> bool:
        return True

    assert annotated.__annotations__["return"] is bool
    assert annotated.__defaults__ == ("a",)


if __name__ == "__main__":
    demo_args_kwargs()
    demo_default_arg_gotcha()
    demo_closures()
    demo_late_binding_gotcha()
    demo_decorators()
    demo_lambdas()
    demo_first_class()
    print("09_functions_closures_decorators: all checks passed")

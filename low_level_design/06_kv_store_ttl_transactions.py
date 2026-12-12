"""
In-Memory Key-Value Store with TTL and Transactions  [Medium]
Concepts: layered state (transaction stack), tombstones, lazy expiry, Command/undo-log alternative

Prompt:
    "Implement an in-memory key-value store. Keys can have a time-to-live.
    Support transactions: BEGIN, COMMIT, ROLLBACK, and they can be nested."

Requirements:
    1. set(key, value, ttl=None): store value; ttl in seconds means the key
       expires at (now + ttl). Setting a key again replaces value AND ttl.
    2. get(key) -> value or None (missing or expired). An expired key behaves as
       if it does not exist (a key is expired when now >= expiry time).
    3. delete(key) -> True if a live key was deleted, else False.
    4. keys() -> sorted list of live keys.
    5. begin() starts a (possibly nested) transaction. Inside a transaction,
       reads see the transaction's own uncommitted writes and deletes.
    6. rollback() discards the innermost transaction's changes.
       commit() merges the innermost transaction into its parent (or into the
       main store if outermost). Either with no open transaction ->
       NoTransactionError.
    7. TTL expiry time is fixed when set() is called (even inside a transaction).
    8. Time comes from an injectable clock.

Out of scope / assumptions:
    - Persistence, concurrency between clients (single client session),
      isolation levels between concurrent transactions.

Follow-ups (discuss or extend):
    - Active expiry: background sweeper / min-heap of expiry times vs lazy.
    - Multiple concurrent clients: per-client transaction stacks, optimistic
      concurrency (versioning) or locking. Isolation levels.
    - Undo-log vs copy-on-write layer: memory/time tradeoffs of each.
    - Count values (COUNT value) in O(1) with transactions (classic follow-up).
    - Persistence: append-only log + snapshotting.

Suggested entities (try first without peeking!):
    Entry          - value + optional expires_at
    TOMBSTONE      - sentinel marking a delete inside a transaction layer
    KVStore        - base dict + stack of transaction layers (dicts)
"""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


class NoTransactionError(Exception):
    pass


@dataclass(frozen=True)
class Entry:
    value: Any
    expires_at: float | None = None

    def is_expired(self, now: float) -> bool:
        raise NotImplementedError


class KVStore:
    def __init__(self, clock: Callable[[], float] = time.time) -> None:
        raise NotImplementedError

    def set(self, key: str, value: Any, ttl: float | None = None) -> None:
        raise NotImplementedError

    def get(self, key: str) -> Any | None:
        raise NotImplementedError

    def delete(self, key: str) -> bool:
        raise NotImplementedError

    def keys(self) -> list[str]:
        raise NotImplementedError

    def begin(self) -> None:
        raise NotImplementedError

    def commit(self) -> None:
        raise NotImplementedError

    def rollback(self) -> None:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    now = [0.0]
    kv = KVStore(clock=lambda: now[0])

    kv.set("a", 1)
    assert kv.get("a") == 1
    assert kv.get("missing") is None

    kv.set("b", 2, ttl=5)
    now[0] = 4.9
    assert kv.get("b") == 2
    now[0] = 5.0
    assert kv.get("b") is None  # expired at exactly now >= expiry
    assert kv.keys() == ["a"]
    assert kv.delete("b") is False  # expired key is not live

    kv.set("c", 3, ttl=10)  # expires at 15
    kv.set("c", 30)  # re-set without ttl -> no expiry
    now[0] = 100.0
    assert kv.get("c") == 30
    assert kv.delete("c") is True
    assert kv.get("c") is None

    # --- transactions
    try:
        kv.rollback()
        raise AssertionError("no transaction open")
    except NoTransactionError:
        pass
    try:
        kv.commit()
        raise AssertionError("no transaction open")
    except NoTransactionError:
        pass

    kv.begin()
    kv.set("a", 10)
    assert kv.get("a") == 10
    kv.begin()  # nested
    kv.set("x", 99)
    kv.delete("a")
    assert kv.get("a") is None and kv.get("x") == 99
    assert kv.keys() == ["x"]
    kv.rollback()  # discard inner
    assert kv.get("x") is None
    assert kv.get("a") == 10
    kv.commit()
    assert kv.get("a") == 10

    kv.begin()
    kv.delete("a")
    kv.set("d", 4)
    kv.rollback()
    assert kv.get("a") == 10 and kv.get("d") is None

    # nested commit merges into parent, parent rollback discards everything
    kv.begin()
    kv.begin()
    kv.set("e", 5)
    kv.commit()
    assert kv.get("e") == 5
    kv.rollback()
    assert kv.get("e") is None

    # TTL set inside a transaction is fixed at set() time
    kv.begin()
    kv.set("t", "temp", ttl=2)  # expires at 102
    kv.commit()
    now[0] = 101.0
    assert kv.get("t") == "temp"
    now[0] = 102.0
    assert kv.get("t") is None
    assert kv.keys() == ["a"]
    print("kv store scenario passed")


if __name__ == "__main__":
    run_scenario()

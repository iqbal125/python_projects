"""
LRU / LFU Cache with Pluggable Eviction Policy  [Medium]
Concepts: Strategy pattern, generics (TypeVar/Generic), O(1) data structures (OrderedDict / DLL + hashmap, freq buckets), thread-safety

Prompt:
    "Design a generic in-memory cache with a fixed capacity. When full, it
    evicts an entry according to an eviction policy. Support LRU and LFU, and
    make it easy to add new policies."

Requirements:
    1. Cache[K, V](capacity, policy). capacity >= 1 else ValueError.
    2. get(key) -> value or None. A hit counts as a use of the key.
    3. put(key, value): insert or update. Updating an existing key never evicts
       and counts as a use. Inserting a new key when full first evicts ONE key
       chosen by the policy.
    4. `key in cache` and len(cache) do NOT count as uses.
    5. LRUPolicy: evict the least recently used key.
    6. LFUPolicy: evict the key with the lowest use count (an insert counts as
       1 use); ties broken by least recently used.
    7. get/put should be O(1) (LFU: O(1) with frequency buckets is the classic
       answer; O(log n) heap is acceptable if you explain it).
    8. An optional on_evict(key, value) callback is invoked for every eviction.

Out of scope / assumptions:
    - TTL, size-in-bytes based capacity, persistence.

Follow-ups (discuss or extend):
    - Make it thread-safe; which operations need the lock? Can reads be lock-free?
    - Add a TTL policy or a FIFO policy without touching Cache (Open/Closed).
    - Write-through / write-back to a backing store.
    - Distributed cache: consistent hashing across nodes.

Suggested entities (try first without peeking!):
    EvictionPolicy[K] (ABC)  - on_insert / on_access / on_remove / victim
    LRUPolicy[K]             - OrderedDict or doubly-linked list
    LFUPolicy[K]             - key -> freq, freq -> OrderedDict of keys, min_freq
    Cache[K, V]              - storage dict + policy + capacity
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable, Hashable
from typing import Generic, TypeVar

K = TypeVar("K", bound=Hashable)
V = TypeVar("V")


class EvictionPolicy(ABC, Generic[K]):
    @abstractmethod
    def on_insert(self, key: K) -> None:
        """A new key was added."""

    @abstractmethod
    def on_access(self, key: K) -> None:
        """An existing key was read or updated."""

    @abstractmethod
    def on_remove(self, key: K) -> None:
        """A key was removed (evicted or deleted); forget it."""

    @abstractmethod
    def victim(self) -> K:
        """Return (but do not remove) the key that should be evicted next."""


class LRUPolicy(EvictionPolicy[K]):
    def __init__(self) -> None:
        raise NotImplementedError

    def on_insert(self, key: K) -> None:
        raise NotImplementedError

    def on_access(self, key: K) -> None:
        raise NotImplementedError

    def on_remove(self, key: K) -> None:
        raise NotImplementedError

    def victim(self) -> K:
        raise NotImplementedError


class LFUPolicy(EvictionPolicy[K]):
    def __init__(self) -> None:
        raise NotImplementedError

    def on_insert(self, key: K) -> None:
        raise NotImplementedError

    def on_access(self, key: K) -> None:
        raise NotImplementedError

    def on_remove(self, key: K) -> None:
        raise NotImplementedError

    def victim(self) -> K:
        raise NotImplementedError


class Cache(Generic[K, V]):
    def __init__(
        self,
        capacity: int,
        policy: EvictionPolicy[K],
        on_evict: Callable[[K, V], None] | None = None,
    ) -> None:
        raise NotImplementedError

    def get(self, key: K) -> V | None:
        raise NotImplementedError

    def put(self, key: K, value: V) -> None:
        raise NotImplementedError

    def __contains__(self, key: object) -> bool:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    try:
        Cache(0, LRUPolicy())
        raise AssertionError("capacity must be >= 1")
    except ValueError:
        pass

    # --- LRU
    evicted: list[tuple[str, int]] = []
    lru: Cache[str, int] = Cache(2, LRUPolicy(), on_evict=lambda k, v: evicted.append((k, v)))
    lru.put("a", 1)
    lru.put("b", 2)
    assert lru.get("a") == 1  # a is now most recent
    lru.put("c", 3)  # evicts b
    assert evicted == [("b", 2)]
    assert lru.get("b") is None
    assert "a" in lru and "c" in lru and len(lru) == 2
    lru.put("a", 10)  # update: no eviction, a most recent
    assert len(lru) == 2 and evicted == [("b", 2)]
    assert "c" in lru  # membership check must not count as use
    lru.put("d", 4)  # evicts c (least recent)
    assert evicted[-1] == ("c", 3)
    assert lru.get("a") == 10 and lru.get("d") == 4

    # --- LFU
    lfu: Cache[str, int] = Cache(2, LFUPolicy())
    lfu.put("a", 1)  # a:1
    lfu.put("b", 2)  # b:1
    lfu.get("a")  # a:2
    lfu.get("a")  # a:3
    lfu.get("b")  # b:2
    lfu.put("c", 3)  # evict b (2 < 3)
    assert lfu.get("b") is None
    assert "a" in lfu and "c" in lfu
    lfu.put("d", 4)  # c:1 vs a:3 -> evict c
    assert "c" not in lfu and "d" in lfu

    # LFU tie-break by LRU
    tie: Cache[str, int] = Cache(2, LFUPolicy())
    tie.put("x", 1)
    tie.put("y", 2)
    tie.put("z", 3)  # x and y both freq 1, x older -> evict x
    assert "x" not in tie and "y" in tie and "z" in tie
    tie.put("y", 20)  # y:2
    tie.put("w", 4)  # z:1 is the only lowest -> evict z
    assert "z" not in tie and tie.get("y") == 20

    # int keys work too (generic)
    nums: Cache[int, str] = Cache(1, LRUPolicy())
    nums.put(1, "one")
    nums.put(2, "two")
    assert nums.get(1) is None and nums.get(2) == "two"
    print("cache scenario passed")


if __name__ == "__main__":
    run_scenario()

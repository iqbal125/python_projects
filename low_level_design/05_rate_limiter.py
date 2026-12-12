"""
Rate Limiter  [Medium]
Concepts: Strategy pattern, token bucket, sliding window log, per-key state, thread-safety, injectable clock

Prompt:
    "Design a rate limiter that an API gateway can call before forwarding each
    request: allow(client_id) -> bool. It should support different algorithms
    and different limits per client tier."

Requirements:
    1. RateLimitStrategy interface: allow(key) -> bool. State is tracked per key;
       keys are independent.
    2. TokenBucket(capacity, refill_rate, clock):
         - each key's bucket starts FULL (capacity tokens)
         - tokens refill continuously at refill_rate tokens/second, capped at capacity
         - a request consumes 1 token if >= 1 token is available, else denied
    3. SlidingWindowLog(limit, window_seconds, clock):
         - a request at time t is allowed if fewer than `limit` ALLOWED requests
           have timestamps in (t - window_seconds, t]
         - denied requests are not recorded
    4. RateLimiter(default_strategy): facade used by the gateway.
         - set_tier(client_id, tier) and register_tier(tier, strategy) let
           specific clients use a different strategy/limit
         - allow(client_id) delegates to the client's tier strategy, or default.
    5. Must be safe to call allow() from multiple threads.

Out of scope / assumptions:
    - Distributed limiting across servers (discuss in follow-ups).
    - Weighted requests (cost != 1).

Follow-ups (discuss or extend):
    - Distributed: Redis + Lua (atomic INCR/EXPIRE or token bucket script),
      or sticky routing. Tradeoffs of local vs global limits.
    - Memory: evict idle keys (TTL); sliding window log is O(limit) per key,
      sliding window COUNTER approximates with O(1).
    - Fixed window vs sliding window: burst at window boundaries.
    - Return retry-after time instead of a bool.

Suggested entities (try first without peeking!):
    RateLimitStrategy (ABC)   - allow(key)
    TokenBucket               - per-key (tokens, last_refill)
    SlidingWindowLog          - per-key deque of timestamps
    RateLimiter               - client -> tier -> strategy routing
"""

from __future__ import annotations

import time
from abc import ABC, abstractmethod
from collections.abc import Callable


class RateLimitStrategy(ABC):
    @abstractmethod
    def allow(self, key: str) -> bool:
        """Return True and record the request if within limit, else False."""


class TokenBucket(RateLimitStrategy):
    def __init__(self, capacity: int, refill_rate: float, clock: Callable[[], float] = time.monotonic) -> None:
        raise NotImplementedError

    def allow(self, key: str) -> bool:
        raise NotImplementedError


class SlidingWindowLog(RateLimitStrategy):
    def __init__(self, limit: int, window_seconds: float, clock: Callable[[], float] = time.monotonic) -> None:
        raise NotImplementedError

    def allow(self, key: str) -> bool:
        raise NotImplementedError


class RateLimiter:
    def __init__(self, default_strategy: RateLimitStrategy) -> None:
        raise NotImplementedError

    def register_tier(self, tier: str, strategy: RateLimitStrategy) -> None:
        raise NotImplementedError

    def set_tier(self, client_id: str, tier: str) -> None:
        """Unknown tier -> KeyError."""
        raise NotImplementedError

    def allow(self, client_id: str) -> bool:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    now = [0.0]
    clock = lambda: now[0]  # noqa: E731

    # --- token bucket: capacity 3, 1 token/sec
    tb = TokenBucket(capacity=3, refill_rate=1.0, clock=clock)
    assert [tb.allow("a") for _ in range(4)] == [True, True, True, False]
    assert tb.allow("b") is True  # independent key
    now[0] = 0.5
    assert tb.allow("a") is False  # only half a token
    now[0] = 1.0
    assert tb.allow("a") is True
    assert tb.allow("a") is False
    now[0] = 100.0  # refill caps at capacity
    assert [tb.allow("a") for _ in range(4)] == [True, True, True, False]

    # --- sliding window log: 2 requests per 10s
    now[0] = 0.0
    sw = SlidingWindowLog(limit=2, window_seconds=10, clock=clock)
    assert sw.allow("k") is True  # t=0
    now[0] = 1.0
    assert sw.allow("k") is True  # t=1
    now[0] = 2.0
    assert sw.allow("k") is False
    now[0] = 9.5
    assert sw.allow("k") is False
    now[0] = 10.0
    assert sw.allow("k") is True  # t=0 fell out of (0, 10]
    now[0] = 10.5
    assert sw.allow("k") is False  # 1 and 10 in window
    now[0] = 11.0
    assert sw.allow("k") is True  # window (1, 11] holds only t=10
    assert sw.allow("other") is True

    # --- facade with tiers
    now[0] = 0.0
    limiter = RateLimiter(SlidingWindowLog(limit=1, window_seconds=60, clock=clock))
    limiter.register_tier("premium", TokenBucket(capacity=5, refill_rate=1, clock=clock))
    limiter.set_tier("vip", "premium")
    assert [limiter.allow("free_user") for _ in range(2)] == [True, False]
    assert sum(limiter.allow("vip") for _ in range(10)) == 5
    try:
        limiter.set_tier("x", "nonexistent")
        raise AssertionError("unknown tier")
    except KeyError:
        pass

    # --- thread-safety: never over-admit
    import threading

    bucket = TokenBucket(capacity=100, refill_rate=0, clock=clock)
    allowed = []

    def worker() -> None:
        for _ in range(50):
            if bucket.allow("shared"):
                allowed.append(1)

    threads = [threading.Thread(target=worker) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(allowed) == 100
    print("rate limiter scenario passed")


if __name__ == "__main__":
    run_scenario()

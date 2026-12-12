"""
URL Shortener (service layer)  [Easy]
Concepts: Strategy (code generation), Repository interface, base62 encoding, TTL with injectable clock, validation

Prompt:
    "Design the core service of a URL shortener like bit.ly: shorten a long URL,
    resolve a short code, support custom aliases and expiring links, and count
    clicks. Skip the HTTP layer and the database - design the classes."

Requirements:
    1. base62_encode(n) with alphabet "0-9a-zA-Z" (0 -> "0", 61 -> "Z", 62 -> "10").
    2. CodeGenerator interface: next_code() -> str. CounterCodeGenerator
       base62-encodes an incrementing counter starting at `start` (default 1).
    3. UrlRepository interface (save/get/exists); InMemoryUrlRepository implements it.
    4. shorten(long_url, custom_alias=None, ttl_seconds=None) -> code:
         - only http:// or https:// URLs with a host -> else ValueError
         - custom alias: 4-30 chars of [0-9a-zA-Z_-]; taken -> AliasTakenError;
           invalid -> ValueError
         - generated codes must skip any code already taken (e.g. by an alias)
         - dedupe: shortening a long URL WITHOUT alias and ttl returns the code
           of an earlier link for that URL that was also created without alias
           and ttl. Alias/ttl links never take part in dedupe.
    5. resolve(code) -> long URL and increments its click count.
       Unknown -> LinkNotFoundError. Expired (now >= created + ttl) ->
       LinkExpiredError (a subclass of LinkNotFoundError).
    6. clicks(code) -> int (LinkNotFoundError if unknown).

Out of scope / assumptions:
    - HTTP redirects (301 vs 302 - discuss), analytics pipeline, auth.

Follow-ups (discuss or extend):
    - Scaling the generator: DB sequence vs ticket server vs pre-allocated
      ranges per app server vs hash(url)+collision handling vs random codes.
    - Read-heavy: cache (LRU) in front of the repository; 301 vs 302 and its
      effect on click counting.
    - Click counting at scale: async counters / batching / stream processing.
    - Custom domains, deleting links, abuse/spam detection.

Suggested entities (try first without peeking!):
    base62_encode()                           - pure function
    CodeGenerator (ABC), CounterCodeGenerator - Strategy for codes
    UrlRecord (dataclass)                     - code, long_url, created_at, expires_at, clicks
    UrlRepository (ABC), InMemoryUrlRepository
    UrlShortener                              - validation + orchestration
"""

from __future__ import annotations

import string
import time
from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass

ALPHABET = string.digits + string.ascii_lowercase + string.ascii_uppercase  # 62 chars


class AliasTakenError(Exception):
    pass


class LinkNotFoundError(KeyError):
    pass


class LinkExpiredError(LinkNotFoundError):
    pass


def base62_encode(n: int) -> str:
    raise NotImplementedError


@dataclass
class UrlRecord:
    code: str
    long_url: str
    created_at: float
    expires_at: float | None = None
    clicks: int = 0
    is_custom: bool = False


class CodeGenerator(ABC):
    @abstractmethod
    def next_code(self) -> str: ...


class CounterCodeGenerator(CodeGenerator):
    def __init__(self, start: int = 1) -> None:
        raise NotImplementedError

    def next_code(self) -> str:
        raise NotImplementedError


class UrlRepository(ABC):
    @abstractmethod
    def save(self, record: UrlRecord) -> None: ...

    @abstractmethod
    def get(self, code: str) -> UrlRecord | None: ...

    @abstractmethod
    def exists(self, code: str) -> bool: ...


class InMemoryUrlRepository(UrlRepository):
    def __init__(self) -> None:
        raise NotImplementedError

    def save(self, record: UrlRecord) -> None:
        raise NotImplementedError

    def get(self, code: str) -> UrlRecord | None:
        raise NotImplementedError

    def exists(self, code: str) -> bool:
        raise NotImplementedError


class UrlShortener:
    def __init__(
        self,
        generator: CodeGenerator | None = None,
        repository: UrlRepository | None = None,
        clock: Callable[[], float] = time.time,
    ) -> None:
        raise NotImplementedError

    def shorten(self, long_url: str, custom_alias: str | None = None, ttl_seconds: float | None = None) -> str:
        raise NotImplementedError

    def resolve(self, code: str) -> str:
        raise NotImplementedError

    def clicks(self, code: str) -> int:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    assert base62_encode(0) == "0"
    assert base62_encode(10) == "a"
    assert base62_encode(61) == "Z"
    assert base62_encode(62) == "10"
    assert base62_encode(62**2) == "100"

    gen = CounterCodeGenerator(start=61)
    assert [gen.next_code() for _ in range(2)] == ["Z", "10"]

    now = [0.0]
    svc = UrlShortener(CounterCodeGenerator(), InMemoryUrlRepository(), clock=lambda: now[0])

    c1 = svc.shorten("https://example.com/a/very/long/path")
    assert svc.resolve(c1) == "https://example.com/a/very/long/path"
    assert svc.shorten("https://example.com/a/very/long/path") == c1  # dedupe

    alias = svc.shorten("http://foo.org", custom_alias="my-foo")
    assert alias == "my-foo" and svc.resolve("my-foo") == "http://foo.org"
    try:
        svc.shorten("http://bar.org", custom_alias="my-foo")
        raise AssertionError("alias taken")
    except AliasTakenError:
        pass
    for bad_alias in ["ab", "has space", "x" * 31]:
        try:
            svc.shorten("http://bar.org", custom_alias=bad_alias)
            raise AssertionError(f"invalid alias {bad_alias!r}")
        except ValueError:
            pass

    codes = {svc.shorten(f"https://site.com/{i}") for i in range(100)}
    assert len(codes) == 100 and c1 not in codes and "my-foo" not in codes

    for bad_url in ["ftp://x.com", "example.com", "https://", ""]:
        try:
            svc.shorten(bad_url)
            raise AssertionError(f"invalid url {bad_url!r}")
        except ValueError:
            pass

    assert svc.clicks(c1) == 1
    svc.resolve(c1)
    svc.resolve(c1)
    assert svc.clicks(c1) == 3

    try:
        svc.resolve("nope404")
        raise AssertionError("unknown code")
    except LinkNotFoundError:
        pass

    tmp = svc.shorten("https://temp.com", ttl_seconds=60)
    assert tmp != svc.shorten("https://temp.com")  # ttl links are not deduped
    now[0] = 59.0
    assert svc.resolve(tmp) == "https://temp.com"
    now[0] = 60.0
    try:
        svc.resolve(tmp)
        raise AssertionError("expired")
    except LinkExpiredError:
        pass

    # generator collision: a custom alias already occupies the next generated code
    svc2 = UrlShortener(CounterCodeGenerator(start=14_776_336), InMemoryUrlRepository(), clock=lambda: now[0])
    first_generated = base62_encode(14_776_336)  # "10000" - a valid 5-char alias
    svc2.shorten("https://alias.com", custom_alias=first_generated)
    code = svc2.shorten("https://generated.com")
    assert code != first_generated and svc2.resolve(code) == "https://generated.com"
    assert svc2.resolve(first_generated) == "https://alias.com"
    print("url shortener scenario passed")


if __name__ == "__main__":
    run_scenario()

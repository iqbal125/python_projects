"""
Logger with Levels and Multiple Sinks  [Easy]
Concepts: Strategy/Observer (sinks), Chain-like filtering, IntEnum ordering, Singleton-ish registry, thread-safety

Prompt:
    "Design a logging library. Loggers have names and minimum levels. A log
    call can be written to several destinations (console, file, in-memory),
    each with its own minimum level and format."

Requirements:
    1. Level is an ordered enum: DEBUG < INFO < WARNING < ERROR.
    2. LogRecord(timestamp, level, logger_name, message) is created per call.
    3. A Sink has a min_level and receives only records with level >= min_level.
       Provided sinks: ConsoleSink (prints), MemorySink (keeps records and
       formatted lines in lists), FileSink (appends lines to a path).
    4. Default line format (format_record):
           f"{timestamp:.3f} [{LEVEL_NAME}] {logger_name}: {message}"
       e.g. "12.500 [ERROR] payments: card declined". Sinks accept an optional
       custom formatter Callable[[LogRecord], str].
    5. Logger(name, level, sinks, clock): drops records below its own level;
       otherwise fans the record out to every sink. Helpers: debug/info/warning/error.
       add_sink / remove_sink at runtime.
    6. A failing sink must not stop other sinks from receiving the record.
    7. LoggerRegistry.get_logger(name) returns the same Logger instance for the
       same name (creating it with registry defaults on first use).
    8. Logging must be safe from multiple threads (no interleaved/lost records
       in MemorySink).

Out of scope / assumptions:
    - Hierarchical logger propagation (a.b -> a), log rotation, async I/O.

Follow-ups (discuss or extend):
    - Async logging: queue + background writer thread; what happens on crash?
    - Hierarchical loggers with propagation (like Python's logging module).
    - Structured logging (JSON), sampling, rate-limiting noisy logs.
    - Why a registry/module-level instance rather than a Singleton class?

Suggested entities (try first without peeking!):
    Level (IntEnum), LogRecord (dataclass)
    Sink (ABC) -> ConsoleSink, MemorySink, FileSink
    Logger          - name, level, sinks, lock
    LoggerRegistry  - name -> Logger
"""

from __future__ import annotations

import time
from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass
from enum import IntEnum


class Level(IntEnum):
    DEBUG = 10
    INFO = 20
    WARNING = 30
    ERROR = 40


@dataclass(frozen=True)
class LogRecord:
    timestamp: float
    level: Level
    logger_name: str
    message: str


def format_record(record: LogRecord) -> str:
    """Default formatter: '12.500 [ERROR] payments: card declined'."""
    raise NotImplementedError


Formatter = Callable[[LogRecord], str]


class Sink(ABC):
    def __init__(self, min_level: Level = Level.DEBUG, formatter: Formatter = format_record) -> None:
        self.min_level = min_level
        self.formatter = formatter

    def handle(self, record: LogRecord) -> None:
        """Filter by min_level, then write."""
        raise NotImplementedError

    @abstractmethod
    def write(self, line: str, record: LogRecord) -> None:
        """Emit one already-formatted line."""


class ConsoleSink(Sink):
    def write(self, line: str, record: LogRecord) -> None:
        raise NotImplementedError


class MemorySink(Sink):
    """Keeps `records: list[LogRecord]` and `lines: list[str]`."""

    def __init__(self, min_level: Level = Level.DEBUG, formatter: Formatter = format_record) -> None:
        super().__init__(min_level, formatter)
        raise NotImplementedError

    def write(self, line: str, record: LogRecord) -> None:
        raise NotImplementedError


class FileSink(Sink):
    def __init__(self, path: str, min_level: Level = Level.DEBUG, formatter: Formatter = format_record) -> None:
        super().__init__(min_level, formatter)
        raise NotImplementedError

    def write(self, line: str, record: LogRecord) -> None:
        raise NotImplementedError


class Logger:
    def __init__(
        self,
        name: str,
        level: Level = Level.INFO,
        sinks: list[Sink] | None = None,
        clock: Callable[[], float] = time.time,
    ) -> None:
        raise NotImplementedError

    def add_sink(self, sink: Sink) -> None:
        raise NotImplementedError

    def remove_sink(self, sink: Sink) -> None:
        raise NotImplementedError

    def log(self, level: Level, message: str) -> None:
        raise NotImplementedError

    def debug(self, message: str) -> None:
        raise NotImplementedError

    def info(self, message: str) -> None:
        raise NotImplementedError

    def warning(self, message: str) -> None:
        raise NotImplementedError

    def error(self, message: str) -> None:
        raise NotImplementedError


class LoggerRegistry:
    def __init__(
        self,
        default_level: Level = Level.INFO,
        default_sinks: list[Sink] | None = None,
        clock: Callable[[], float] = time.time,
    ) -> None:
        raise NotImplementedError

    def get_logger(self, name: str) -> Logger:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    import os
    import tempfile
    import threading

    now = [12.5]
    clock = lambda: now[0]  # noqa: E731

    assert format_record(LogRecord(12.5, Level.ERROR, "payments", "card declined")) == \
        "12.500 [ERROR] payments: card declined"
    assert Level.DEBUG < Level.INFO < Level.WARNING < Level.ERROR

    everything = MemorySink(Level.DEBUG)
    errors_only = MemorySink(Level.ERROR)
    log = Logger("payments", Level.INFO, [everything, errors_only], clock)

    log.debug("hidden")  # below logger level
    log.info("started")
    now[0] = 13.0
    log.error("card declined")
    assert everything.lines == ["12.500 [INFO] payments: started", "13.000 [ERROR] payments: card declined"]
    assert [r.message for r in errors_only.records] == ["card declined"]
    assert errors_only.records[0] == LogRecord(13.0, Level.ERROR, "payments", "card declined")

    # custom formatter
    short = MemorySink(Level.DEBUG, formatter=lambda r: f"{r.level.name[0]}:{r.message}")
    log.add_sink(short)
    log.warning("slow")
    assert short.lines == ["W:slow"]
    log.remove_sink(short)
    log.warning("again")
    assert short.lines == ["W:slow"]

    # failing sink does not break others
    class BrokenSink(Sink):
        def write(self, line: str, record: LogRecord) -> None:
            raise OSError("disk full")

    log2 = Logger("svc", Level.DEBUG, [BrokenSink(), everything], clock)
    log2.info("still delivered")
    assert everything.lines[-1].endswith("svc: still delivered")

    # file sink
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "app.log")
        flog = Logger("file", Level.DEBUG, [FileSink(path, Level.WARNING)], clock)
        flog.info("skip me")
        flog.warning("w1")
        flog.error("e1")
        with open(path, encoding="utf-8") as f:
            assert f.read().splitlines() == ["13.000 [WARNING] file: w1", "13.000 [ERROR] file: e1"]

    # registry returns same instance
    reg = LoggerRegistry(default_level=Level.WARNING, default_sinks=[MemorySink()], clock=clock)
    a1, a2, b = reg.get_logger("a"), reg.get_logger("a"), reg.get_logger("b")
    assert a1 is a2 and a1 is not b

    # thread-safety
    sink = MemorySink()
    tlog = Logger("t", Level.DEBUG, [sink], clock)
    threads = [threading.Thread(target=lambda: [tlog.info("x") for _ in range(500)]) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(sink.records) == 4000 and len(sink.lines) == 4000
    print("logger scenario passed")


if __name__ == "__main__":
    run_scenario()

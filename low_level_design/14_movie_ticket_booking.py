"""
Movie Ticket Booking (BookMyShow)  [Hard]
Concepts: seat holds with expiry (two-phase booking), all-or-nothing reservation, locking / thread-safety, injectable clock

Prompt:
    "Design the booking core of a movie ticket system. Users pick seats for a
    show; the seats are held for a few minutes while they pay, then the booking
    is confirmed. Two users must never get the same seat."

Requirements:
    1. add_show(show_id, movie, rows, seats_per_row): seat ids are row letter +
       1-based number: "A1".."A{n}", "B1", ... Duplicate show -> ValueError.
    2. available_seats(show_id) -> set of seat ids neither booked nor actively held.
    3. hold(show_id, user_id, seats) -> Hold(hold_id, show_id, user_id, seats,
       expires_at = now + hold_seconds). ALL-OR-NOTHING: if any seat is booked,
       actively held, or doesn't exist -> SeatUnavailableError and nothing is held.
    4. A hold expires when now >= expires_at; expired holds free their seats
       (lazily is fine) and can no longer be confirmed.
    5. confirm(hold_id) -> Booking(booking_id, show_id, user_id, seats).
       Expired -> HoldExpiredError. Unknown/already-used hold -> KeyError.
    6. release(hold_id): user abandons the hold; seats become available.
    7. cancel_booking(booking_id): seats become available again.
    8. Thread-safe: concurrent hold() calls for the same seat -> exactly one wins.

Out of scope / assumptions:
    - Payments (assume confirm is called after payment succeeds), pricing tiers,
      search by city/theatre/movie (mention the catalogue model though).

Follow-ups (discuss or extend):
    - Multiple app servers: holds in Redis with TTL (SET NX PX) or DB row locks
      (SELECT ... FOR UPDATE) / optimistic versioning on seat rows.
    - Lock granularity: one lock per show vs per seat (and deadlock-free
      ordering when locking several seats).
    - Payment succeeds but confirm arrives after expiry: refund vs extend.
    - Seat pricing by category (Strategy), waitlists, notifications.

Suggested entities (try first without peeking!):
    Movie, Theatre/Screen, Show     - catalogue (Show owns its seat map)
    SeatStatus (enum)               - AVAILABLE / HELD / BOOKED
    Hold, Booking (dataclasses)
    BookingService                  - holds, bookings, locks, clock
"""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum


class SeatUnavailableError(Exception):
    pass


class HoldExpiredError(Exception):
    pass


class SeatStatus(Enum):
    AVAILABLE = "available"
    HELD = "held"
    BOOKED = "booked"


@dataclass(frozen=True)
class Hold:
    hold_id: str
    show_id: str
    user_id: str
    seats: frozenset[str]
    expires_at: float


@dataclass(frozen=True)
class Booking:
    booking_id: str
    show_id: str
    user_id: str
    seats: frozenset[str]


class Show:
    def __init__(self, show_id: str, movie: str, rows: int, seats_per_row: int) -> None:
        raise NotImplementedError


class BookingService:
    def __init__(self, clock: Callable[[], float] = time.time, hold_seconds: float = 300) -> None:
        raise NotImplementedError

    def add_show(self, show_id: str, movie: str, rows: int, seats_per_row: int) -> None:
        raise NotImplementedError

    def available_seats(self, show_id: str) -> set[str]:
        raise NotImplementedError

    def hold(self, show_id: str, user_id: str, seats: list[str]) -> Hold:
        raise NotImplementedError

    def confirm(self, hold_id: str) -> Booking:
        raise NotImplementedError

    def release(self, hold_id: str) -> None:
        raise NotImplementedError

    def cancel_booking(self, booking_id: str) -> None:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    import threading

    now = [0.0]
    svc = BookingService(clock=lambda: now[0], hold_seconds=300)
    svc.add_show("s1", "Dune", rows=2, seats_per_row=3)
    all_seats = {"A1", "A2", "A3", "B1", "B2", "B3"}
    assert svc.available_seats("s1") == all_seats
    try:
        svc.add_show("s1", "Dune", 1, 1)
        raise AssertionError("duplicate show")
    except ValueError:
        pass

    h1 = svc.hold("s1", "alice", ["A1", "A2"])
    assert h1.seats == frozenset({"A1", "A2"}) and h1.expires_at == 300
    assert svc.available_seats("s1") == all_seats - {"A1", "A2"}

    try:
        svc.hold("s1", "bob", ["A2", "A3"])  # A2 is held
        raise AssertionError("A2 is held")
    except SeatUnavailableError:
        pass
    assert "A3" in svc.available_seats("s1")  # all-or-nothing: A3 not held

    try:
        svc.hold("s1", "bob", ["Z9"])
        raise AssertionError("seat does not exist")
    except SeatUnavailableError:
        pass

    now[0] = 300.0  # expires exactly now
    assert svc.available_seats("s1") == all_seats
    try:
        svc.confirm(h1.hold_id)
        raise AssertionError("hold expired")
    except HoldExpiredError:
        pass

    h2 = svc.hold("s1", "bob", ["A2", "A3"])  # seats free again
    now[0] = 400.0
    booking = svc.confirm(h2.hold_id)
    assert booking.user_id == "bob" and booking.seats == frozenset({"A2", "A3"})
    now[0] = 10_000.0  # booked seats never expire
    assert svc.available_seats("s1") == all_seats - {"A2", "A3"}
    try:
        svc.confirm(h2.hold_id)
        raise AssertionError("hold already used")
    except KeyError:
        pass
    try:
        svc.hold("s1", "carol", ["A3"])
        raise AssertionError("A3 is booked")
    except SeatUnavailableError:
        pass

    h3 = svc.hold("s1", "carol", ["B1"])
    svc.release(h3.hold_id)
    assert "B1" in svc.available_seats("s1")

    svc.cancel_booking(booking.booking_id)
    assert svc.available_seats("s1") == all_seats

    # concurrency: 20 users race for B2 -> exactly one hold succeeds
    wins: list[str] = []
    barrier = threading.Barrier(20)

    def attempt(uid: str) -> None:
        barrier.wait()
        try:
            svc.hold("s1", uid, ["B2", "B3"])
            wins.append(uid)
        except SeatUnavailableError:
            pass

    threads = [threading.Thread(target=attempt, args=(f"u{i}",)) for i in range(20)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(wins) == 1
    print("movie booking scenario passed")


if __name__ == "__main__":
    run_scenario()

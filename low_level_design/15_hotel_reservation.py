"""
Hotel Reservation System  [Medium]
Concepts: interval overlap on half-open date ranges, Strategy (pricing / room assignment), enums, thread-safety

Prompt:
    "Design a hotel reservation system. Guests search for available rooms of a
    type for a date range, book, and cancel."

Requirements:
    1. add_room(number, room_type, price_per_night). Duplicate number -> ValueError.
    2. Stays are half-open date ranges [check_in, check_out): a guest checking
       out on Jan 3 does not conflict with another checking in on Jan 3.
       check_out <= check_in -> ValueError.
    3. search(room_type, check_in, check_out) -> available rooms of that type
       for the whole range, sorted by room number.
    4. book(guest, room_type, check_in, check_out) -> Reservation for the
       LOWEST-numbered available room of that type.
       total_price = nights * room.price_per_night.
       Nothing available -> NoAvailabilityError.
    5. cancel(reservation_id): frees the room for those dates. Unknown or
       already cancelled -> KeyError.
    6. reservations_for(guest) -> the guest's active reservations, ordered by
       check-in date.

Out of scope / assumptions:
    - Payments, check-in/out flow, housekeeping, overbooking.

Follow-ups (discuss or extend):
    - Dynamic pricing (weekend/seasonal) via PricingStrategy.
    - Efficient availability: per-room sorted intervals + bisect, or a
      per-date inventory count per room type (how real systems do it).
    - Concurrency: two guests booking the last room; DB constraint vs lock vs
      optimistic retry. Idempotency keys for retried booking requests.
    - Modify a reservation (dates/room) atomically.

Suggested entities (try first without peeking!):
    RoomType (enum), Room (dataclass)
    DateRange           - half-open interval with overlaps()
    Reservation         - id, guest, room, range, total_price
    Hotel               - rooms, reservations index, search/book/cancel
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from enum import Enum


class RoomType(Enum):
    SINGLE = "single"
    DOUBLE = "double"
    SUITE = "suite"


class NoAvailabilityError(Exception):
    pass


@dataclass(frozen=True)
class Room:
    number: int
    room_type: RoomType
    price_per_night: int


@dataclass(frozen=True)
class DateRange:
    check_in: date
    check_out: date

    def __post_init__(self) -> None:
        """Validate check_out > check_in (ValueError)."""
        raise NotImplementedError

    @property
    def nights(self) -> int:
        raise NotImplementedError

    def overlaps(self, other: DateRange) -> bool:
        """Half-open overlap test."""
        raise NotImplementedError


@dataclass(frozen=True)
class Reservation:
    reservation_id: str
    guest: str
    room_number: int
    stay: DateRange
    total_price: int


class Hotel:
    def __init__(self) -> None:
        raise NotImplementedError

    def add_room(self, number: int, room_type: RoomType, price_per_night: int) -> None:
        raise NotImplementedError

    def search(self, room_type: RoomType, check_in: date, check_out: date) -> list[Room]:
        raise NotImplementedError

    def book(self, guest: str, room_type: RoomType, check_in: date, check_out: date) -> Reservation:
        raise NotImplementedError

    def cancel(self, reservation_id: str) -> None:
        raise NotImplementedError

    def reservations_for(self, guest: str) -> list[Reservation]:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    def d(day: int) -> date:
        return date(2026, 1, day)

    hotel = Hotel()
    hotel.add_room(101, RoomType.SINGLE, 100)
    hotel.add_room(102, RoomType.SINGLE, 120)
    hotel.add_room(201, RoomType.DOUBLE, 200)
    try:
        hotel.add_room(101, RoomType.SUITE, 999)
        raise AssertionError("duplicate room")
    except ValueError:
        pass

    assert [r.number for r in hotel.search(RoomType.SINGLE, d(1), d(3))] == [101, 102]

    r1 = hotel.book("alice", RoomType.SINGLE, d(1), d(3))
    assert r1.room_number == 101 and r1.total_price == 200 and r1.stay.nights == 2

    r2 = hotel.book("bob", RoomType.SINGLE, d(2), d(4))
    assert r2.room_number == 102 and r2.total_price == 240

    try:
        hotel.book("carol", RoomType.SINGLE, d(2), d(3))
        raise AssertionError("both singles taken on Jan 2")
    except NoAvailabilityError:
        pass

    r3 = hotel.book("carol", RoomType.SINGLE, d(3), d(5))  # 101 frees on Jan 3 (half-open)
    assert r3.room_number == 101 and r3.total_price == 200

    # Jan 1 night: 101 is alice's, 102 is free (bob arrives Jan 2)
    assert [r.number for r in hotel.search(RoomType.SINGLE, d(1), d(2))] == [102]
    assert hotel.search(RoomType.SINGLE, d(2), d(4)) == []
    assert [r.number for r in hotel.search(RoomType.DOUBLE, d(1), d(30))] == [201]

    assert hotel.reservations_for("carol") == [r3]
    r4 = hotel.book("carol", RoomType.DOUBLE, d(1), d(2))
    assert hotel.reservations_for("carol") == [r4, r3]  # ordered by check-in

    hotel.cancel(r1.reservation_id)
    assert [r.number for r in hotel.search(RoomType.SINGLE, d(1), d(2))] == [101, 102]
    try:
        hotel.cancel(r1.reservation_id)
        raise AssertionError("already cancelled")
    except KeyError:
        pass
    assert hotel.reservations_for("alice") == []

    try:
        hotel.book("dave", RoomType.SINGLE, d(5), d(5))
        raise AssertionError("zero-night stay")
    except ValueError:
        pass
    try:
        hotel.search(RoomType.SINGLE, d(6), d(4))
        raise AssertionError("check_out before check_in")
    except ValueError:
        pass
    print("hotel scenario passed")


if __name__ == "__main__":
    run_scenario()

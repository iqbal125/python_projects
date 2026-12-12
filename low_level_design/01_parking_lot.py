"""
Parking Lot  [Medium]
Concepts: Strategy (pricing / spot allocation), enums, encapsulation, thread-safety

Prompt:
    "Design a parking lot system. The lot has several levels, each with spots
    of different sizes. Vehicles of different types arrive, get a ticket, park,
    and pay when they leave."

Requirements:
    1. Vehicle types: MOTORCYCLE, CAR, TRUCK. Spot sizes: SMALL, MEDIUM, LARGE.
       - motorcycle fits any spot; car fits MEDIUM or LARGE; truck fits LARGE only.
    2. park(vehicle) assigns the SMALLEST spot size that fits and is free
       (searching levels in order), and returns a Ticket.
    3. If no fitting spot is free, park raises ParkingFullError.
    4. A vehicle (by plate) already parked cannot park again -> ValueError.
    5. unpark(ticket_id) frees the spot and returns the fee. Unknown/used
       ticket -> KeyError.
    6. Fee is computed by a pluggable PricingStrategy. HourlyPricing charges
       rate[vehicle_type] per STARTED hour, minimum 1 hour
       (e.g. 2.5h at $2/h -> 3 * 2 = 6.0).
    7. available_spots(size) returns the number of free spots of that size
       across all levels.
    8. Time comes from an injectable clock (seconds).

Out of scope / assumptions:
    - Payments, gates/hardware, reservations, multiple entrances.
    - A vehicle occupies exactly one spot.

Follow-ups (discuss or extend):
    - Two entrances call park() concurrently: how do you avoid double-assigning
      a spot? (lock per level? per lot? optimistic retry?)
    - How would you find a free spot in O(1) instead of scanning? (free-lists
      per size, heaps keyed by distance to entrance)
    - Add EV charging spots / handicapped spots without modifying park().
    - Different pricing on weekends; flat daily max.

Suggested entities (try first without peeking!):
    VehicleType, SpotSize (enums)  - classification
    Vehicle                         - plate + type
    ParkingSpot                     - id, size, current vehicle
    Level                           - owns spots, finds a free spot of a size
    Ticket                          - ticket id, plate, spot, entry time
    PricingStrategy / HourlyPricing - fee computation
    ParkingLot                      - facade: park / unpark / availability
"""

from __future__ import annotations

import time
from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum


class VehicleType(Enum):
    MOTORCYCLE = "motorcycle"
    CAR = "car"
    TRUCK = "truck"


class SpotSize(Enum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3


class ParkingFullError(Exception):
    pass


@dataclass(frozen=True)
class Vehicle:
    plate: str
    type: VehicleType


@dataclass
class Ticket:
    ticket_id: str
    plate: str
    spot_id: str
    spot_size: SpotSize
    entry_time: float


class PricingStrategy(ABC):
    @abstractmethod
    def fee(self, vehicle_type: VehicleType, duration_seconds: float) -> float:
        """Return the fee for a stay of the given duration."""


class HourlyPricing(PricingStrategy):
    def __init__(self, rates: dict[VehicleType, float]) -> None:
        """rates: price per started hour, per vehicle type."""
        raise NotImplementedError

    def fee(self, vehicle_type: VehicleType, duration_seconds: float) -> float:
        """Charge per started hour, minimum one hour."""
        raise NotImplementedError


class ParkingSpot:
    def __init__(self, spot_id: str, size: SpotSize) -> None:
        raise NotImplementedError

    def can_fit(self, vehicle: Vehicle) -> bool:
        """True if the spot is free and the vehicle's type fits this size."""
        raise NotImplementedError


class Level:
    def __init__(self, level_id: int, spot_counts: dict[SpotSize, int]) -> None:
        """Create spot_counts[size] spots of each size on this level."""
        raise NotImplementedError


class ParkingLot:
    def __init__(
        self,
        levels: list[dict[SpotSize, int]],
        pricing: PricingStrategy,
        clock: Callable[[], float] = time.time,
    ) -> None:
        """levels[i] maps spot size -> number of spots on level i."""
        raise NotImplementedError

    def park(self, vehicle: Vehicle) -> Ticket:
        """Assign the smallest free fitting spot; raise ParkingFullError / ValueError."""
        raise NotImplementedError

    def unpark(self, ticket_id: str) -> float:
        """Free the spot, return the fee. Unknown ticket -> KeyError."""
        raise NotImplementedError

    def available_spots(self, size: SpotSize) -> int:
        """Number of free spots of exactly this size across all levels."""
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    now = [0.0]
    clock = lambda: now[0]  # noqa: E731
    pricing = HourlyPricing({VehicleType.MOTORCYCLE: 1.0, VehicleType.CAR: 2.0, VehicleType.TRUCK: 5.0})
    lot = ParkingLot([{SpotSize.SMALL: 1, SpotSize.MEDIUM: 1, SpotSize.LARGE: 1}], pricing, clock)

    assert pricing.fee(VehicleType.CAR, 1) == 2.0  # minimum one hour
    assert pricing.fee(VehicleType.CAR, 3600) == 2.0
    assert pricing.fee(VehicleType.CAR, 3601) == 4.0

    bike = lot.park(Vehicle("M-1", VehicleType.MOTORCYCLE))
    assert bike.spot_size == SpotSize.SMALL  # smallest that fits
    assert lot.available_spots(SpotSize.SMALL) == 0

    car1 = lot.park(Vehicle("C-1", VehicleType.CAR))
    assert car1.spot_size == SpotSize.MEDIUM
    car2 = lot.park(Vehicle("C-2", VehicleType.CAR))
    assert car2.spot_size == SpotSize.LARGE  # medium full -> bigger spot is ok
    assert lot.available_spots(SpotSize.LARGE) == 0

    try:
        lot.park(Vehicle("T-1", VehicleType.TRUCK))
        raise AssertionError("expected ParkingFullError")
    except ParkingFullError:
        pass

    now[0] = 2.5 * 3600
    assert lot.unpark(car1.ticket_id) == 6.0  # 3 started hours * $2
    assert lot.available_spots(SpotSize.MEDIUM) == 1

    try:
        lot.unpark(car1.ticket_id)
        raise AssertionError("ticket reuse must fail")
    except KeyError:
        pass

    try:
        lot.park(Vehicle("T-1", VehicleType.TRUCK))  # medium free, truck needs large
        raise AssertionError("expected ParkingFullError")
    except ParkingFullError:
        pass

    lot.unpark(car2.ticket_id)
    truck = lot.park(Vehicle("T-1", VehicleType.TRUCK))
    assert truck.spot_size == SpotSize.LARGE

    # same plate cannot be parked twice (even when spots are free)
    lot2 = ParkingLot([{SpotSize.MEDIUM: 2}], pricing, clock)
    lot2.park(Vehicle("C-9", VehicleType.CAR))
    try:
        lot2.park(Vehicle("C-9", VehicleType.CAR))
        raise AssertionError("same plate parked twice")
    except ValueError:
        pass
    print("parking lot scenario passed")


if __name__ == "__main__":
    run_scenario()

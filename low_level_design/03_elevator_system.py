"""
Elevator System  [Hard]
Concepts: Strategy (dispatching), state per elevator, simulation via discrete ticks, LOOK/SCAN scheduling

Prompt:
    "Design an elevator control system for a building with N elevators and F
    floors. People press up/down buttons on a floor (hall calls) and floor
    buttons inside a car (car calls). Decide which elevator serves each call
    and how elevators move."

Requirements:
    1. Floors are 0..num_floors-1. Elevators are ids 0..num_elevators-1, all
       start at floor 0, IDLE. Any out-of-range floor/elevator -> ValueError.
    2. request_pickup(floor, direction) chooses an elevator via a pluggable
       DispatchStrategy, adds `floor` as a stop for it, and returns its id.
       Default strategy: NearestElevatorStrategy = smallest |elevator.floor - floor|,
       ties broken by lowest elevator id.
    3. request_floor(elevator_id, floor) adds a stop for that elevator (car call).
    4. Time advances only via step(). Each step, every elevator with pending
       stops moves ONE floor toward its next stop; if the floor it arrives at is
       a stop, that stop is cleared ("doors open"). step() returns the list of
       (elevator_id, floor) stops served during this tick, ordered by elevator id.
    5. Movement uses LOOK: keep moving in the current direction while there are
       stops ahead in that direction, then reverse. An idle elevator heads toward
       its nearest stop. With no stops left the elevator becomes IDLE.
       Car calls and hall calls are treated the same as stops.
    6. status() returns ElevatorStatus(id, floor, direction) for each elevator,
       ordered by id. After each step/request, direction is the way the
       elevator will move next under LOOK (UP/DOWN), or IDLE if it has no stops.

Out of scope / assumptions:
    - Door timing, capacity/weight, emergency mode.
    - A request for the floor the idle elevator is already on may be served on
      the next step (not tested).

Follow-ups (discuss or extend):
    - Better dispatching: prefer elevators already moving toward the caller in
      the same direction; minimise expected wait; zoning for tall buildings.
    - Hall calls should only be served when travelling in the requested
      direction (true SCAN with direction-aware stops).
    - Real-time: run each elevator in its own thread; requests arrive from many
      threads. What shared state needs a lock? Use a queue per elevator?
    - Add maintenance mode / VIP / express elevators (Open/Closed principle).

Suggested entities (try first without peeking!):
    Direction (enum)                        - UP, DOWN, IDLE
    ElevatorStatus (dataclass)              - read-only snapshot
    Elevator                                - floor, direction, pending stops, step()
    DispatchStrategy / NearestElevatorStrategy - picks an elevator for a hall call
    ElevatorSystem                          - facade: validates, routes requests, ticks
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum


class Direction(Enum):
    UP = "up"
    DOWN = "down"
    IDLE = "idle"


@dataclass(frozen=True)
class ElevatorStatus:
    id: int
    floor: int
    direction: Direction


class Elevator:
    def __init__(self, elevator_id: int) -> None:
        raise NotImplementedError

    def add_stop(self, floor: int) -> None:
        raise NotImplementedError

    def step(self) -> bool:
        """Move one floor using LOOK; return True if a stop was served on arrival."""
        raise NotImplementedError

    def status(self) -> ElevatorStatus:
        raise NotImplementedError


class DispatchStrategy(ABC):
    @abstractmethod
    def choose(self, elevators: list[Elevator], floor: int, direction: Direction) -> Elevator:
        """Pick the elevator that should serve a hall call."""


class NearestElevatorStrategy(DispatchStrategy):
    def choose(self, elevators: list[Elevator], floor: int, direction: Direction) -> Elevator:
        """Smallest distance; ties -> lowest id."""
        raise NotImplementedError


class ElevatorSystem:
    def __init__(
        self,
        num_elevators: int,
        num_floors: int,
        dispatcher: DispatchStrategy | None = None,
    ) -> None:
        raise NotImplementedError

    def request_pickup(self, floor: int, direction: Direction) -> int:
        """Hall call: assign an elevator, add the stop, return elevator id."""
        raise NotImplementedError

    def request_floor(self, elevator_id: int, floor: int) -> None:
        """Car call: add a stop for the given elevator."""
        raise NotImplementedError

    def step(self) -> list[tuple[int, int]]:
        """Advance one tick; return (elevator_id, floor) stops served this tick."""
        raise NotImplementedError

    def status(self) -> list[ElevatorStatus]:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    sys1 = ElevatorSystem(num_elevators=1, num_floors=10)
    assert sys1.status() == [ElevatorStatus(0, 0, Direction.IDLE)]

    sys1.request_floor(0, 5)
    sys1.request_floor(0, 2)
    assert sys1.step() == []  # 0 -> 1
    assert sys1.status()[0] == ElevatorStatus(0, 1, Direction.UP)
    assert sys1.step() == [(0, 2)]  # arrives at 2, serves it

    assert sys1.request_pickup(4, Direction.DOWN) == 0  # only elevator
    assert sys1.step() == []  # 3
    assert sys1.step() == [(0, 4)]  # stops treated alike (LOOK serves 4 on the way)
    assert sys1.step() == [(0, 5)]
    assert sys1.status()[0] == ElevatorStatus(0, 5, Direction.IDLE)
    assert sys1.step() == []  # idle: nothing happens
    assert sys1.status()[0].floor == 5

    # reversal: stops below -> moves down, serves 3 before 1
    sys1.request_floor(0, 1)
    sys1.request_floor(0, 3)
    served: list[tuple[int, int]] = []
    for _ in range(4):
        served += sys1.step()
    assert served == [(0, 3), (0, 1)]
    assert sys1.status()[0] == ElevatorStatus(0, 1, Direction.IDLE)

    # LOOK keeps direction: going up from 1 toward 6; a stop at 0 waits
    sys1.request_floor(0, 6)
    sys1.step()  # at 2, moving up
    sys1.request_floor(0, 0)
    served = []
    for _ in range(4):
        served += sys1.step()  # 3,4,5,6
    assert served == [(0, 6)]
    assert sys1.status()[0].direction == Direction.DOWN  # still has stop at 0
    for _ in range(6):
        served += sys1.step()
    assert served[-1] == (0, 0)
    assert sys1.status()[0] == ElevatorStatus(0, 0, Direction.IDLE)

    # dispatching with two elevators
    sys2 = ElevatorSystem(num_elevators=2, num_floors=10)
    sys2.request_floor(0, 8)
    for _ in range(8):
        sys2.step()
    assert [s.floor for s in sys2.status()] == [8, 0]
    assert sys2.request_pickup(2, Direction.UP) == 1  # elevator 1 is nearer
    assert sys2.request_pickup(7, Direction.DOWN) == 0
    assert sys2.step() == [(0, 7)]
    assert sys2.step() == [(1, 2)]

    sys3 = ElevatorSystem(num_elevators=2, num_floors=10)
    assert sys3.request_pickup(3, Direction.UP) == 0  # tie -> lowest id

    for bad in (lambda: sys2.request_floor(0, 10), lambda: sys2.request_floor(5, 1),
                lambda: sys2.request_pickup(-1, Direction.UP)):
        try:
            bad()
            raise AssertionError("expected ValueError")
        except ValueError:
            pass
    print("elevator scenario passed")


if __name__ == "__main__":
    run_scenario()

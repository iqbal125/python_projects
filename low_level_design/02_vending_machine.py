"""
Vending Machine  [Medium]
Concepts: State pattern, encapsulation, custom exceptions, inventory management

Prompt:
    "Design a vending machine. Customers insert coins, pick a product, and get
    the product plus change. They can cancel at any time before buying."

Requirements:
    1. Accepted coins (cents): 5, 10, 25, 100. Any other value -> ValueError
       (the coin is rejected, balance unchanged).
    2. The machine has states. Exposed as `state` (MachineState enum):
         IDLE       - balance is 0
         HAS_MONEY  - balance > 0
       Implement behaviour with the State pattern (one class per state).
    3. add_product(code, name, price, quantity) stocks a slot (operator action;
       adding to an existing code increases quantity).
    4. select(code) in HAS_MONEY:
         - unknown code -> KeyError
         - quantity 0 -> SoldOutError (balance kept, still HAS_MONEY)
         - balance < price -> InsufficientFundsError (balance kept)
         - else dispense: decrement stock, return (product name, change in
           cents), balance resets to 0, state -> IDLE.
    5. select(...) or cancel() in IDLE -> InvalidStateError.
    6. cancel() refunds the full balance (returns cents) and goes to IDLE.
    7. balance and stock(code) are readable.

Out of scope / assumptions:
    - Unlimited coins for change; change is returned as a total in cents.
    - No card payments, no admin auth.

Follow-ups (discuss or extend):
    - Limited coin inventory: return change with fewest coins, or refuse the sale
      if exact change is impossible (coin change DP).
    - Add a MAINTENANCE state; add card payments (new state? new strategy?).
    - Two users can't use one machine at once, but a remote "restock" API can run
      concurrently with a sale: what needs locking?

Suggested entities (try first without peeking!):
    MachineState (enum)                      - externally visible state
    State (ABC), IdleState, HasMoneyState     - behaviour per state
    Product / Slot                            - name, price, quantity
    VendingMachine                            - context: holds balance, inventory, current state
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum

ACCEPTED_COINS = frozenset({5, 10, 25, 100})


class MachineState(Enum):
    IDLE = "idle"
    HAS_MONEY = "has_money"


class VendingError(Exception):
    pass


class InvalidStateError(VendingError):
    pass


class SoldOutError(VendingError):
    pass


class InsufficientFundsError(VendingError):
    pass


@dataclass
class Slot:
    code: str
    name: str
    price: int
    quantity: int


class State(ABC):
    """One subclass per machine state; the machine delegates to its current state."""

    @property
    @abstractmethod
    def kind(self) -> MachineState: ...

    @abstractmethod
    def insert_coin(self, machine: VendingMachine, cents: int) -> None: ...

    @abstractmethod
    def select(self, machine: VendingMachine, code: str) -> tuple[str, int]: ...

    @abstractmethod
    def cancel(self, machine: VendingMachine) -> int: ...


class IdleState(State):
    """Accepts coins (-> HAS_MONEY). select/cancel raise InvalidStateError."""


class HasMoneyState(State):
    """Accepts more coins; select dispenses or raises; cancel refunds."""


class VendingMachine:
    def __init__(self) -> None:
        raise NotImplementedError

    @property
    def state(self) -> MachineState:
        raise NotImplementedError

    @property
    def balance(self) -> int:
        raise NotImplementedError

    def add_product(self, code: str, name: str, price: int, quantity: int) -> None:
        raise NotImplementedError

    def stock(self, code: str) -> int:
        """Remaining quantity for a code (KeyError if unknown)."""
        raise NotImplementedError

    def insert_coin(self, cents: int) -> None:
        raise NotImplementedError

    def select(self, code: str) -> tuple[str, int]:
        """Return (product name, change in cents)."""
        raise NotImplementedError

    def cancel(self) -> int:
        """Refund the balance; return the refunded cents."""
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    vm = VendingMachine()
    vm.add_product("A1", "Chips", 65, 2)
    vm.add_product("B1", "Soda", 125, 0)
    assert vm.state == MachineState.IDLE and vm.balance == 0

    try:
        vm.select("A1")
        raise AssertionError("cannot select with no money")
    except InvalidStateError:
        pass
    try:
        vm.cancel()
        raise AssertionError("cannot cancel in IDLE")
    except InvalidStateError:
        pass

    try:
        vm.insert_coin(3)
        raise AssertionError("3c coin must be rejected")
    except ValueError:
        pass
    assert vm.balance == 0 and vm.state == MachineState.IDLE

    vm.insert_coin(25)
    vm.insert_coin(25)
    assert vm.state == MachineState.HAS_MONEY and vm.balance == 50

    try:
        vm.select("A1")
        raise AssertionError("50 < 65")
    except InsufficientFundsError:
        pass
    assert vm.balance == 50 and vm.state == MachineState.HAS_MONEY

    try:
        vm.select("B1")
        raise AssertionError("sold out")
    except SoldOutError:
        pass
    try:
        vm.select("ZZ")
        raise AssertionError("unknown code")
    except KeyError:
        pass

    vm.insert_coin(100)
    assert vm.select("A1") == ("Chips", 85)
    assert vm.state == MachineState.IDLE and vm.balance == 0
    assert vm.stock("A1") == 1

    vm.insert_coin(10)
    vm.insert_coin(5)
    assert vm.cancel() == 15
    assert vm.state == MachineState.IDLE and vm.balance == 0

    vm.add_product("B1", "Soda", 125, 1)  # restock
    vm.insert_coin(100)
    vm.insert_coin(25)
    assert vm.select("B1") == ("Soda", 0)
    assert vm.stock("B1") == 0
    print("vending machine scenario passed")


if __name__ == "__main__":
    run_scenario()

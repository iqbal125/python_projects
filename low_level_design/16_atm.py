"""
ATM  [Medium]
Concepts: State machine (State pattern or transition table), dependency injection (Bank interface), greedy cash dispensing, atomicity

Prompt:
    "Design an ATM. A user inserts a card, enters a PIN, and can check balance,
    withdraw cash, or deposit. The ATM talks to the bank and has a limited
    supply of notes."

Requirements:
    1. ATM states (ATMState): IDLE -> CARD_INSERTED -> AUTHENTICATED -> (eject) IDLE.
       Any operation in the wrong state -> InvalidStateError.
    2. insert_card(card): IDLE only. A blocked card -> CardBlockedError (stay IDLE).
    3. enter_pin(pin) -> bool (CARD_INSERTED only). Correct -> AUTHENTICATED.
       3 consecutive wrong PINs -> card is blocked at the bank, card retained,
       ATM returns to IDLE.
    4. balance() -> int (AUTHENTICATED).
    5. withdraw(amount) -> dict[note -> count] (AUTHENTICATED):
         - amount <= 0 or bank balance insufficient -> InsufficientFundsError
           (non-positive amount may raise ValueError instead)
         - the CashDispenser picks notes greedily, largest first, limited by the
           notes it holds; if the exact amount can't be formed that way ->
           CannotDispenseError
         - on any error nothing changes (bank balance AND note counts)
         - on success the bank is debited and notes removed
    6. deposit(amount) credits the bank account (AUTHENTICATED; cash counting
       is out of scope).
    7. eject_card() -> IDLE (from CARD_INSERTED or AUTHENTICATED).
    8. The ATM depends on a Bank interface; InMemoryBank implements it.

Out of scope / assumptions:
    - Receipts, multiple accounts per card, transfers, network failures.

Follow-ups (discuss or extend):
    - Greedy fails for some note sets (e.g. 60 with {50, 20, 20, 20}): use
      bounded coin-change DP instead.
    - Bank call succeeds but the dispenser jams: compensating transaction /
      two-phase approach (reserve notes, debit, dispense, release/rollback).
    - Session timeout -> auto eject (needs a clock).
    - Daily withdrawal limits (Chain of Responsibility of validators).

Suggested entities (try first without peeking!):
    ATMState (enum) + State classes (Idle/CardInserted/Authenticated) or a transition table
    Bank (ABC) / InMemoryBank   - verify_pin, balance, debit, credit, block_card
    CashDispenser               - notes inventory, plan + dispense
    ATM                         - context: current state, card, failed attempts
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from enum import Enum


class ATMState(Enum):
    IDLE = "idle"
    CARD_INSERTED = "card_inserted"
    AUTHENTICATED = "authenticated"


class ATMError(Exception):
    pass


class InvalidStateError(ATMError):
    pass


class CardBlockedError(ATMError):
    pass


class InsufficientFundsError(ATMError):
    pass


class CannotDispenseError(ATMError):
    pass


class Bank(ABC):
    @abstractmethod
    def verify_pin(self, card: str, pin: str) -> bool: ...

    @abstractmethod
    def is_blocked(self, card: str) -> bool: ...

    @abstractmethod
    def block_card(self, card: str) -> None: ...

    @abstractmethod
    def balance(self, card: str) -> int: ...

    @abstractmethod
    def debit(self, card: str, amount: int) -> None:
        """Raise InsufficientFundsError if balance < amount."""

    @abstractmethod
    def credit(self, card: str, amount: int) -> None: ...


class InMemoryBank(Bank):
    def __init__(self) -> None:
        raise NotImplementedError

    def add_account(self, card: str, pin: str, balance: int) -> None:
        raise NotImplementedError

    def verify_pin(self, card: str, pin: str) -> bool:
        raise NotImplementedError

    def is_blocked(self, card: str) -> bool:
        raise NotImplementedError

    def block_card(self, card: str) -> None:
        raise NotImplementedError

    def balance(self, card: str) -> int:
        raise NotImplementedError

    def debit(self, card: str, amount: int) -> None:
        raise NotImplementedError

    def credit(self, card: str, amount: int) -> None:
        raise NotImplementedError


class CashDispenser:
    def __init__(self, notes: dict[int, int]) -> None:
        """notes: denomination -> count."""
        raise NotImplementedError

    def plan(self, amount: int) -> dict[int, int]:
        """Greedy largest-first plan without changing inventory; CannotDispenseError if impossible."""
        raise NotImplementedError

    def dispense(self, plan: dict[int, int]) -> None:
        """Remove the planned notes from inventory."""
        raise NotImplementedError

    def total_cash(self) -> int:
        raise NotImplementedError


class ATM:
    MAX_PIN_ATTEMPTS = 3

    def __init__(self, bank: Bank, dispenser: CashDispenser) -> None:
        raise NotImplementedError

    @property
    def state(self) -> ATMState:
        raise NotImplementedError

    def insert_card(self, card: str) -> None:
        raise NotImplementedError

    def enter_pin(self, pin: str) -> bool:
        raise NotImplementedError

    def balance(self) -> int:
        raise NotImplementedError

    def withdraw(self, amount: int) -> dict[int, int]:
        raise NotImplementedError

    def deposit(self, amount: int) -> None:
        raise NotImplementedError

    def eject_card(self) -> None:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    def expect(exc: type[Exception], fn) -> None:  # type: ignore[no-untyped-def]
        try:
            fn()
            raise AssertionError(f"expected {exc.__name__}")
        except exc:
            pass

    bank = InMemoryBank()
    bank.add_account("1111", "1234", 500)
    bank.add_account("2222", "0000", 100)
    dispenser = CashDispenser({100: 2, 50: 1, 20: 5})
    atm = ATM(bank, dispenser)
    assert atm.state == ATMState.IDLE and dispenser.total_cash() == 350

    expect(InvalidStateError, lambda: atm.withdraw(20))
    expect(InvalidStateError, lambda: atm.enter_pin("1234"))
    expect(InvalidStateError, lambda: atm.eject_card())

    atm.insert_card("1111")
    assert atm.state == ATMState.CARD_INSERTED
    expect(InvalidStateError, lambda: atm.balance())
    expect(InvalidStateError, lambda: atm.insert_card("2222"))
    assert atm.enter_pin("9999") is False
    assert atm.state == ATMState.CARD_INSERTED
    assert atm.enter_pin("1234") is True
    assert atm.state == ATMState.AUTHENTICATED
    assert atm.balance() == 500

    assert atm.withdraw(170) == {100: 1, 50: 1, 20: 1}
    assert atm.balance() == 330 and dispenser.total_cash() == 180

    expect(InsufficientFundsError, lambda: atm.withdraw(1000))
    expect(CannotDispenseError, lambda: atm.withdraw(15))  # not formable
    expect(CannotDispenseError, lambda: atm.withdraw(200))  # bank ok, ATM has only 100 + 4x20
    assert atm.balance() == 330 and dispenser.total_cash() == 180  # nothing changed

    assert atm.withdraw(140) == {100: 1, 20: 2}
    assert dispenser.total_cash() == 40

    atm.deposit(60)
    assert atm.balance() == 250
    atm.eject_card()
    assert atm.state == ATMState.IDLE

    # three wrong PINs -> blocked and retained
    atm.insert_card("2222")
    assert atm.enter_pin("1") is False
    assert atm.enter_pin("2") is False
    assert atm.enter_pin("3") is False
    assert atm.state == ATMState.IDLE
    assert bank.is_blocked("2222")
    expect(CardBlockedError, lambda: atm.insert_card("2222"))
    assert atm.state == ATMState.IDLE

    # a successful PIN resets the attempt counter
    atm.insert_card("1111")
    atm.enter_pin("x")
    atm.enter_pin("y")
    assert atm.enter_pin("1234") is True
    atm.eject_card()
    atm.insert_card("1111")
    atm.enter_pin("x")
    atm.enter_pin("y")
    assert atm.state == ATMState.CARD_INSERTED and not bank.is_blocked("1111")
    print("ATM scenario passed")


if __name__ == "__main__":
    run_scenario()

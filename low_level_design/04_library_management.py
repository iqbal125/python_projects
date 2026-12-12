"""
Library Management System  [Medium]
Concepts: entity modelling (Book vs BookCopy), queues for reservations, injectable clock, fines

Prompt:
    "Design a library system. Members can search the catalogue, borrow and
    return books, reserve books that are checked out, and pay late fines."

Requirements:
    1. add_book(isbn, title, author, copies) adds a title with N physical copies
       (adding an existing isbn adds more copies).
    2. register_member(member_id, name). Unknown member/isbn -> KeyError.
    3. search(title=None, author=None) returns books whose title/author contain
       the given text (case-insensitive); results sorted by title.
    4. checkout(member_id, isbn) -> Loan with due_date = now + loan_days.
         - no copy available to this member -> NotAvailableError
         - member already has max_loans active loans -> LoanLimitError
    5. return_book(member_id, isbn) -> fine (float). Fine = fine_per_day for each
       started day past the due date (0.0 if on time). Not borrowed -> KeyError.
    6. reserve(member_id, isbn): joins a FIFO waitlist (only allowed when no
       copy is available, else ValueError). When a copy is returned, it is held
       for the first member in the waitlist: only that member can check it out.
    7. available_copies(isbn): copies on the shelf that anyone could borrow
       right now (held copies don't count).
    8. Time comes from an injectable clock (seconds since epoch).

Out of scope / assumptions:
    - Fine payment flow, hold expiry, librarian roles, multiple branches.

Follow-ups (discuss or extend):
    - Holds expire after 3 days and pass to the next member.
    - Notify members (Observer) when a reserved book becomes available.
    - Different member tiers (student/faculty) with different limits (Strategy).
    - Two members check out the last copy at the same time.

Suggested entities (try first without peeking!):
    Book       - isbn, title, author (catalogue entry)
    BookCopy   - a physical copy; status AVAILABLE / LOANED / HELD
    Member     - id, name, active loans
    Loan       - member, isbn, copy, checkout time, due date
    Library    - facade: catalogue, loans, reservations, fines
"""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum

DAY = 86_400.0


class LibraryError(Exception):
    pass


class NotAvailableError(LibraryError):
    pass


class LoanLimitError(LibraryError):
    pass


class CopyStatus(Enum):
    AVAILABLE = "available"
    LOANED = "loaned"
    HELD = "held"


@dataclass(frozen=True)
class Book:
    isbn: str
    title: str
    author: str


@dataclass
class Loan:
    member_id: str
    isbn: str
    copy_id: str
    checkout_time: float
    due_date: float


class BookCopy:
    def __init__(self, copy_id: str, isbn: str) -> None:
        raise NotImplementedError


class Member:
    def __init__(self, member_id: str, name: str) -> None:
        raise NotImplementedError


class Library:
    def __init__(
        self,
        clock: Callable[[], float] = time.time,
        loan_days: int = 14,
        fine_per_day: float = 0.5,
        max_loans: int = 3,
    ) -> None:
        raise NotImplementedError

    def add_book(self, isbn: str, title: str, author: str, copies: int = 1) -> None:
        raise NotImplementedError

    def register_member(self, member_id: str, name: str) -> None:
        raise NotImplementedError

    def search(self, title: str | None = None, author: str | None = None) -> list[Book]:
        raise NotImplementedError

    def available_copies(self, isbn: str) -> int:
        raise NotImplementedError

    def checkout(self, member_id: str, isbn: str) -> Loan:
        raise NotImplementedError

    def return_book(self, member_id: str, isbn: str) -> float:
        """Return the copy, compute fine, hand the copy to the waitlist if any."""
        raise NotImplementedError

    def reserve(self, member_id: str, isbn: str) -> None:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    now = [1_000_000.0]
    lib = Library(clock=lambda: now[0], loan_days=14, fine_per_day=0.5, max_loans=2)
    lib.add_book("111", "Dune", "Frank Herbert", copies=1)
    lib.add_book("222", "Dune Messiah", "Frank Herbert", copies=2)
    lib.add_book("333", "Neuromancer", "William Gibson", copies=1)
    for mid, name in [("alice", "Alice"), ("bob", "Bob"), ("carol", "Carol")]:
        lib.register_member(mid, name)

    assert [b.title for b in lib.search(title="dune")] == ["Dune", "Dune Messiah"]
    assert [b.isbn for b in lib.search(author="GIBSON")] == ["333"]
    assert lib.search(title="nothing") == []

    loan = lib.checkout("alice", "111")
    assert loan.due_date == now[0] + 14 * DAY
    assert lib.available_copies("111") == 0

    try:
        lib.checkout("bob", "111")
        raise AssertionError("no copies left")
    except NotAvailableError:
        pass

    try:
        lib.reserve("carol", "222")
        raise AssertionError("copies available -> just borrow it")
    except ValueError:
        pass

    lib.reserve("bob", "111")

    now[0] += 16 * DAY  # two days late
    assert lib.return_book("alice", "111") == 1.0
    assert lib.available_copies("111") == 0  # held for bob

    try:
        lib.checkout("carol", "111")
        raise AssertionError("copy is held for bob")
    except NotAvailableError:
        pass

    lib.checkout("bob", "111")
    now[0] += 3 * DAY
    assert lib.return_book("bob", "111") == 0.0  # on time
    assert lib.available_copies("111") == 1  # no waitlist -> back on shelf

    now[0] += 1
    lib.checkout("carol", "111")
    now[0] += 14 * DAY + 1  # 1 second late -> one started day
    assert lib.return_book("carol", "111") == 0.5

    lib.checkout("alice", "222")
    lib.checkout("alice", "333")
    try:
        lib.checkout("alice", "222")
        raise AssertionError("max 2 loans")
    except LoanLimitError:
        pass

    try:
        lib.return_book("bob", "222")
        raise AssertionError("bob never borrowed 222")
    except KeyError:
        pass
    try:
        lib.checkout("nobody", "222")
        raise AssertionError("unknown member")
    except KeyError:
        pass
    print("library scenario passed")


if __name__ == "__main__":
    run_scenario()

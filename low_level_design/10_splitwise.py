"""
Splitwise / Expense Sharing  [Medium]
Concepts: Strategy (split types), integer money (cents), balance ledger, greedy debt simplification

Prompt:
    "Design an expense-sharing app like Splitwise. Users add expenses paid by
    one person and split among several people equally, by exact amounts, or
    by percentages. Show who owes whom, and suggest a minimal set of payments
    to settle up."

Requirements:
    1. Money is integer cents (never floats).
    2. add_user(user_id). Unknown user anywhere -> KeyError.
    3. add_expense(paid_by, amount, split) records an expense. Split strategies:
         - EqualSplit(participants): amount // n each; the leftover cents go one
           each to the first participants in the given order
           (1000 among [a, b, c] -> a=334, b=333, c=333)
         - ExactSplit({user: cents}): must sum to amount, else ValueError
         - PercentSplit({user: percent}): percents must sum to 100 (use a small
           float tolerance), else ValueError; share = amount * pct // 100, leftover cents to the first
           users in insertion order
       The payer may or may not be a participant. amount <= 0 -> ValueError.
    4. owes(debtor, creditor) -> net cents debtor owes creditor (0 if none or if
       the creditor actually owes the debtor). Pairwise debts net out.
    5. net_balance(user) -> total owed TO the user minus total the user owes
       (positive = should receive money). Sum over all users is always 0.
    6. settle_up(debtor, creditor, cents) records a payment.
    7. simplify() -> list of (debtor, creditor, cents) transfers such that
       executing them zeroes every net balance, using at most
       (number of users with non-zero balance - 1) transfers.
       Does not modify state.

Out of scope / assumptions:
    - Groups, currencies, notifications, persistence.

Follow-ups (discuss or extend):
    - True minimum number of transfers is NP-hard (subset-sum); greedy
      max-creditor/max-debtor with heaps is the standard answer.
    - Groups with separate ledgers; multi-currency.
    - Concurrent add_expense calls from different devices.
    - Add a new split type (shares, e.g. 2:1:1) without editing add_expense.

Suggested entities (try first without peeking!):
    SplitStrategy (ABC)                 - compute(amount) -> {user: share}
    EqualSplit, ExactSplit, PercentSplit
    Expense (dataclass)                 - payer, amount, shares
    Ledger / BalanceSheet               - pairwise balances
    ExpenseManager                      - facade
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


class SplitStrategy(ABC):
    @abstractmethod
    def compute(self, amount: int) -> dict[str, int]:
        """Return each participant's share in cents; shares sum to amount."""


class EqualSplit(SplitStrategy):
    def __init__(self, participants: list[str]) -> None:
        raise NotImplementedError

    def compute(self, amount: int) -> dict[str, int]:
        raise NotImplementedError


class ExactSplit(SplitStrategy):
    def __init__(self, shares: dict[str, int]) -> None:
        raise NotImplementedError

    def compute(self, amount: int) -> dict[str, int]:
        raise NotImplementedError


class PercentSplit(SplitStrategy):
    def __init__(self, percents: dict[str, float]) -> None:
        raise NotImplementedError

    def compute(self, amount: int) -> dict[str, int]:
        raise NotImplementedError


@dataclass(frozen=True)
class Expense:
    paid_by: str
    amount: int
    shares: dict[str, int]


class ExpenseManager:
    def __init__(self) -> None:
        raise NotImplementedError

    def add_user(self, user_id: str) -> None:
        raise NotImplementedError

    def add_expense(self, paid_by: str, amount: int, split: SplitStrategy) -> Expense:
        raise NotImplementedError

    def owes(self, debtor: str, creditor: str) -> int:
        raise NotImplementedError

    def net_balance(self, user_id: str) -> int:
        raise NotImplementedError

    def settle_up(self, debtor: str, creditor: str, cents: int) -> None:
        raise NotImplementedError

    def simplify(self) -> list[tuple[str, str, int]]:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    assert EqualSplit(["a", "b", "c"]).compute(1000) == {"a": 334, "b": 333, "c": 333}
    assert PercentSplit({"a": 50, "b": 25, "c": 25}).compute(1000) == {"a": 500, "b": 250, "c": 250}
    assert sum(PercentSplit({"a": 33.33, "b": 33.33, "c": 33.34}).compute(100).values()) == 100
    for bad in (lambda: ExactSplit({"a": 100}).compute(150), lambda: PercentSplit({"a": 60, "b": 30}).compute(100)):
        try:
            bad()
            raise AssertionError("expected ValueError")
        except ValueError:
            pass

    em = ExpenseManager()
    for u in ["A", "B", "C", "D"]:
        em.add_user(u)

    em.add_expense("A", 3000, EqualSplit(["A", "B", "C"]))
    assert em.owes("B", "A") == 1000 and em.owes("C", "A") == 1000
    assert em.owes("A", "B") == 0
    assert em.net_balance("A") == 2000

    em.add_expense("B", 1000, ExactSplit({"C": 1000}))  # payer not a participant
    assert em.owes("C", "B") == 1000
    assert em.net_balance("B") == 0 and em.net_balance("C") == -2000

    # pairwise netting: B pays 400 for A -> B owes A 1000 - 400 = 600
    em.add_expense("B", 400, ExactSplit({"A": 400}))
    assert em.owes("B", "A") == 600 and em.owes("A", "B") == 0

    assert sum(em.net_balance(u) for u in "ABCD") == 0
    balances = {u: em.net_balance(u) for u in "ABCD"}
    assert balances == {"A": 1600, "B": 400, "C": -2000, "D": 0}

    plan = em.simplify()
    assert len(plan) <= 2  # 3 non-zero users -> at most 2 transfers
    after = dict(balances)
    for debtor, creditor, cents in plan:
        assert cents > 0
        after[debtor] += cents
        after[creditor] -= cents
    assert all(v == 0 for v in after.values())
    assert {u: em.net_balance(u) for u in "ABCD"} == balances  # simplify is read-only

    em.settle_up("C", "A", 1000)
    em.settle_up("C", "B", 1000)
    assert em.owes("C", "A") == 0 and em.owes("C", "B") == 0
    em.settle_up("B", "A", 600)
    assert all(em.net_balance(u) == 0 for u in "ABCD")
    assert em.simplify() == []

    # percent split with the payer included
    em.add_expense("D", 1000, PercentSplit({"D": 50, "A": 25, "B": 25}))
    assert em.owes("A", "D") == 250 and em.net_balance("D") == 500
    assert em.simplify() and len(em.simplify()) <= 2

    for bad in (lambda: em.add_expense("Z", 100, EqualSplit(["A"])),
                lambda: em.add_expense("A", 100, EqualSplit(["Z"]))):
        try:
            bad()
            raise AssertionError("unknown user")
        except KeyError:
            pass
    try:
        em.add_expense("A", 0, EqualSplit(["A", "B"]))
        raise AssertionError("amount must be positive")
    except ValueError:
        pass
    print("splitwise scenario passed")


if __name__ == "__main__":
    run_scenario()

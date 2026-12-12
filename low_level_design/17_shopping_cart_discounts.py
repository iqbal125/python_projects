"""
Shopping Cart, Inventory and Discount Rules  [Medium]
Concepts: Strategy + Chain of Responsibility (ordered discount rules), integer money, atomic checkout, Open/Closed principle

Prompt:
    "Design the cart and checkout for an e-commerce site. Products have stock.
    Marketing wants configurable promotions: buy-X-get-Y-free, percent off
    above a threshold, flat coupons. Promotions apply in a configured order."

Requirements:
    1. Inventory: add_product(sku, name, price_cents, stock); stock(sku);
       unknown sku -> KeyError.
    2. Cart(inventory): add_item(sku, qty) - the cart's total qty for a sku may not
       exceed current stock -> OutOfStockError (cart unchanged).
       remove_item(sku, qty=None) removes qty (or all). subtotal() in cents.
       qty <= 0 -> ValueError.
    3. DiscountRule interface: apply(lines, running_total) -> discount cents
       (never more than running_total). `name` identifies the rule.
       Rules provided:
         - BuyXGetYFree(sku, buy, free): for every (buy + free) units of sku,
           `free` units are free.
         - PercentOffOver(threshold, percent): if running_total >= threshold,
           take percent% off the running total (rounded down to whole cents).
         - FlatOff(amount): subtract amount (capped at running_total).
    4. CheckoutService(inventory, rules).quote(cart) -> Receipt(subtotal,
       discounts=[(rule name, cents)] only for rules with discount > 0, total).
       Rules apply IN ORDER; each sees the running total after previous rules.
    5. checkout(cart) -> Receipt: re-validates stock for every line, then
       decrements stock for all lines atomically (all or nothing; if any line
       lacks stock -> OutOfStockError and no stock changes). Cart is emptied.
       Empty cart -> ValueError.

Out of scope / assumptions:
    - Taxes, shipping, payments, user accounts, coupon codes validation.

Follow-ups (discuss or extend):
    - Rule conflicts / exclusivity ("not combinable with other offers"), rule
      priority, best-discount-wins selection.
    - Concurrency: two carts check out the last unit; reserve stock at add-time
      vs at checkout; DB conditional update (stock >= qty).
    - Category-based rules; time-limited rules (inject clock).
    - Loading rules from config (Factory + registry).

Suggested entities (try first without peeking!):
    Product, Inventory           - catalogue + stock
    CartLine (dataclass), Cart   - sku -> qty, price lookups
    DiscountRule (ABC) + rules   - Strategy objects, applied as a chain
    Receipt (dataclass)
    CheckoutService              - pricing pipeline + atomic stock decrement
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


class OutOfStockError(Exception):
    pass


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: int


@dataclass(frozen=True)
class CartLine:
    sku: str
    unit_price: int
    qty: int

    @property
    def total(self) -> int:
        return self.unit_price * self.qty


@dataclass(frozen=True)
class Receipt:
    subtotal: int
    discounts: list[tuple[str, int]] = field(default_factory=list)
    total: int = 0


class Inventory:
    def __init__(self) -> None:
        raise NotImplementedError

    def add_product(self, sku: str, name: str, price: int, stock: int) -> None:
        raise NotImplementedError

    def product(self, sku: str) -> Product:
        raise NotImplementedError

    def stock(self, sku: str) -> int:
        raise NotImplementedError


class Cart:
    def __init__(self, inventory: Inventory) -> None:
        raise NotImplementedError

    def add_item(self, sku: str, qty: int = 1) -> None:
        raise NotImplementedError

    def remove_item(self, sku: str, qty: int | None = None) -> None:
        raise NotImplementedError

    def lines(self) -> list[CartLine]:
        raise NotImplementedError

    def subtotal(self) -> int:
        raise NotImplementedError


class DiscountRule(ABC):
    name: str = "rule"

    @abstractmethod
    def apply(self, lines: list[CartLine], running_total: int) -> int:
        """Return discount in cents, 0 <= discount <= running_total."""


class BuyXGetYFree(DiscountRule):
    def __init__(self, sku: str, buy: int, free: int) -> None:
        raise NotImplementedError

    def apply(self, lines: list[CartLine], running_total: int) -> int:
        raise NotImplementedError


class PercentOffOver(DiscountRule):
    def __init__(self, threshold: int, percent: int) -> None:
        raise NotImplementedError

    def apply(self, lines: list[CartLine], running_total: int) -> int:
        raise NotImplementedError


class FlatOff(DiscountRule):
    def __init__(self, amount: int) -> None:
        raise NotImplementedError

    def apply(self, lines: list[CartLine], running_total: int) -> int:
        raise NotImplementedError


class CheckoutService:
    def __init__(self, inventory: Inventory, rules: list[DiscountRule]) -> None:
        raise NotImplementedError

    def quote(self, cart: Cart) -> Receipt:
        raise NotImplementedError

    def checkout(self, cart: Cart) -> Receipt:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    inv = Inventory()
    inv.add_product("apple", "Apple", 100, stock=10)
    inv.add_product("bread", "Bread", 250, stock=2)

    cart = Cart(inv)
    cart.add_item("apple", 5)
    cart.add_item("bread", 2)
    try:
        cart.add_item("bread", 1)  # would be 3 > stock 2
        raise AssertionError("out of stock")
    except OutOfStockError:
        pass
    try:
        cart.add_item("ghost", 1)
        raise AssertionError("unknown sku")
    except KeyError:
        pass
    assert cart.subtotal() == 1000
    assert sorted((l.sku, l.qty) for l in cart.lines()) == [("apple", 5), ("bread", 2)]

    rules: list[DiscountRule] = [BuyXGetYFree("apple", buy=2, free=1), PercentOffOver(800, 10)]
    svc = CheckoutService(inv, rules)
    q = svc.quote(cart)
    # 5 apples -> one full group of 3 -> 1 free apple (100); 900 >= 800 -> 10% = 90
    assert q.subtotal == 1000 and q.total == 810
    assert [cents for _, cents in q.discounts] == [100, 90]
    assert inv.stock("apple") == 10  # quote doesn't touch stock

    # order matters: percent first, then bogo
    q2 = CheckoutService(inv, [PercentOffOver(800, 10), BuyXGetYFree("apple", 2, 1)]).quote(cart)
    assert q2.total == 1000 - 100 - 100  # 10% of 1000, then 1 free apple

    # threshold not met -> rule omitted from discounts
    small = Cart(inv)
    small.add_item("apple", 2)
    r = CheckoutService(inv, [PercentOffOver(800, 10), FlatOff(50)]).quote(small)
    assert r.subtotal == 200 and [cents for _, cents in r.discounts] == [50] and r.total == 150

    # flat off capped at running total
    assert CheckoutService(inv, [FlatOff(10_000)]).quote(small).total == 0

    receipt = svc.checkout(cart)
    assert receipt.total == 810
    assert inv.stock("apple") == 5 and inv.stock("bread") == 0
    assert cart.lines() == [] and cart.subtotal() == 0
    try:
        svc.checkout(cart)
        raise AssertionError("empty cart")
    except ValueError:
        pass

    # atomic checkout: stock changed after items were added
    c1, c2 = Cart(inv), Cart(inv)
    c1.add_item("apple", 3)
    c2.add_item("apple", 4)
    svc.checkout(c2)  # apples 5 -> 1
    try:
        svc.checkout(c1)  # needs 3, only 1 left
        raise AssertionError("stock changed")
    except OutOfStockError:
        pass
    assert inv.stock("apple") == 1

    cart3 = Cart(inv)
    cart3.add_item("apple", 1)
    cart3.remove_item("apple")
    assert cart3.lines() == []
    try:
        cart3.add_item("apple", 0)
        raise AssertionError("qty must be positive")
    except ValueError:
        pass
    print("shopping cart scenario passed")


if __name__ == "__main__":
    run_scenario()

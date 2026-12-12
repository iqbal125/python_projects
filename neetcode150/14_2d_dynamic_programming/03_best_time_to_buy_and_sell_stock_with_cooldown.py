"""
Best Time to Buy and Sell Stock with Cooldown  [Medium]  LeetCode #309
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/
Pattern: State machine DP (hold / sold / rest)

Prompt:
    prices[i] is a stock's price on day i. You may make as many buy/sell transactions as
    you like, but you can hold at most one share at a time, and after selling you must
    wait one full day (cooldown) before buying again. Return the maximum profit.

Examples:
    max_profit([1, 2, 3, 0, 2]) -> 3   # buy, sell, cooldown, buy, sell
    max_profit([1]) -> 0

Constraints:
    - 1 <= len(prices) <= 5000
    - 0 <= prices[i] <= 1000

Target complexity: O(n) time, O(1) space
Hint: Track three states per day: holding a share, just sold, and resting (free to buy).
"""


def max_profit(prices: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 0, 2],), 3),
        (([1],), 0),
        (([5, 4, 3],), 0),
        (([1, 2, 4],), 3),
        (([6, 1, 6, 4, 3, 0, 2],), 7),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = max_profit(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  max_profit{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

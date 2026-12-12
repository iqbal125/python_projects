"""
Best Time to Buy and Sell Stock  [Easy]  LeetCode #121
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Pattern: Sliding window / running minimum

Prompt:
    `prices[i]` is a stock's price on day i. You may buy one share on some day and sell
    it on a strictly later day. Return the maximum profit achievable, or 0 if no trade
    makes money.

Examples:
    max_profit([7, 1, 5, 3, 6, 4]) -> 5   # buy at 1, sell at 6
    max_profit([7, 6, 4, 3, 1]) -> 0

Constraints:
    - 1 <= len(prices) <= 10^5
    - 0 <= prices[i] <= 10^4

Target complexity: O(n) time, O(1) space
Hint: Keep track of the cheapest price seen so far.
"""


def max_profit(prices: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([7, 1, 5, 3, 6, 4],), 5),
        (([7, 6, 4, 3, 1],), 0),
        (([1],), 0),
        (([2, 4, 1],), 2),
        (([3, 2, 6, 5, 0, 3],), 4),
        (([2, 1, 2, 1, 0, 1, 2],), 2),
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

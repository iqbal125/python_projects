"""
Coin Change  [Medium]  LeetCode #322
https://leetcode.com/problems/coin-change/
Pattern: 1D DP (unbounded knapsack, minimise count)

Prompt:
    You have coin denominations `coins` (unlimited supply of each) and a target `amount`.
    Return the fewest coins whose values sum exactly to amount, or -1 if no combination
    works. An amount of 0 needs 0 coins.

Examples:
    coin_change([1, 2, 5], 11) -> 3   # 5 + 5 + 1
    coin_change([2], 3) -> -1
    coin_change([1], 0) -> 0

Constraints:
    - 1 <= len(coins) <= 12
    - 1 <= coins[i] <= 2^31 - 1
    - 0 <= amount <= 10^4

Target complexity: O(amount * len(coins)) time, O(amount) space
Hint: dp[a] = 1 + min(dp[a - c]) over coins c that fit.
"""


def coin_change(coins: list[int], amount: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 5], 11), 3),
        (([2], 3), -1),
        (([1], 0), 0),
        (([186, 419, 83, 408], 6249), 20),
        (([2, 5, 10, 1], 27), 4),
        (([3, 7], 5), -1),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = coin_change(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  coin_change{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

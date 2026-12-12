"""
Coin Change II  [Medium]  LeetCode #518
https://leetcode.com/problems/coin-change-ii/
Pattern: Unbounded knapsack (count combinations)

Prompt:
    Given a target amount and coin denominations (unlimited supply of each), return the
    number of distinct combinations of coins that sum to amount. Order does not matter
    (1+2 and 2+1 are the same combination). If amount is 0 there is exactly one way.

Examples:
    change(5, [1, 2, 5]) -> 4   # 5, 2+2+1, 2+1+1+1, 1+1+1+1+1
    change(3, [2]) -> 0

Constraints:
    - 0 <= amount <= 5000
    - 1 <= len(coins) <= 300
    - 1 <= coins[i] <= 5000
    - coin values are distinct
    - the answer fits in a signed 32-bit integer

Target complexity: O(amount * len(coins)) time, O(amount) space
Hint: Loop over coins in the outer loop so each combination is counted only once.
"""


def change(amount: int, coins: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((5, [1, 2, 5]), 4),
        ((3, [2]), 0),
        ((10, [10]), 1),
        ((0, [7]), 1),
        ((12, [1, 2, 5]), 13),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = change(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  change{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

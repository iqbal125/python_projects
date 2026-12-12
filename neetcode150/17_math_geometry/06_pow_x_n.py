"""
Pow(x, n)  [Medium]  LeetCode #50
https://leetcode.com/problems/powx-n/
Pattern: Fast exponentiation (binary exponent)

Prompt:
    Compute x raised to the integer power n without using built-in power helpers
    (`**`, pow, math.pow). n can be negative or zero. Results are compared with a small
    floating-point tolerance.

Examples:
    my_pow(2.0, 10) -> 1024.0
    my_pow(2.1, 3) -> 9.261
    my_pow(2.0, -2) -> 0.25

Constraints:
    - -100.0 < x < 100.0
    - -2^31 <= n <= 2^31 - 1
    - n is an integer
    - x != 0 or n > 0
    - -10^4 <= result <= 10^4

Target complexity: O(log n) time, O(1) space (iterative) or O(log n) (recursive)
Hint: x^n = (x^(n/2))^2, times one extra x when n is odd; handle n < 0 via 1/x.
"""


def my_pow(x: float, n: int) -> float:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((2.0, 10), 1024.0),
        ((2.1, 3), 9.261),
        ((2.0, -2), 0.25),
        ((2.0, 0), 1.0),
        ((-2.0, 3), -8.0),
        ((0.5, -2), 4.0),
        ((1.0, 2147483647), 1.0),
        ((2.0, -2147483648), 0.0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = my_pow(*args)
            ok = isinstance(got, (int, float)) and abs(got - expected) <= 1e-6 * max(1.0, abs(expected))
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  my_pow{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

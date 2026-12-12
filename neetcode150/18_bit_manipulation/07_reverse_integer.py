"""
Reverse Integer  [Medium]  LeetCode #7
https://leetcode.com/problems/reverse-integer/
Pattern: Digit popping with overflow check

Prompt:
    Given a 32-bit signed integer x, return x with its decimal digits reversed (the sign
    stays in front; trailing zeros of x disappear). If the reversed value falls outside
    the signed 32-bit range [-2^31, 2^31 - 1], return 0. Pretend the environment cannot
    store 64-bit integers.

Examples:
    reverse(123) -> 321
    reverse(-123) -> -321
    reverse(120) -> 21

Constraints:
    - -2^31 <= x <= 2^31 - 1

Target complexity: O(log |x|) time, O(1) space
Hint: Pop digits with % and // (careful: Python's % and // round toward -inf for negatives).
"""


def reverse(x: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((123,), 321),
        ((-123,), -321),
        ((120,), 21),
        ((0,), 0),
        ((1534236469,), 0),
        ((-2147483648,), 0),
        ((1463847412,), 2147483641),
        ((-1463847412,), -2147483641),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = reverse(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  reverse{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

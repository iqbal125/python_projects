"""
Multiply Strings  [Medium]  LeetCode #43
https://leetcode.com/problems/multiply-strings/
Pattern: Grade-school multiplication with a digit array

Prompt:
    Two non-negative integers are given as decimal strings. Return their product as a
    string. Do not convert the inputs to integers directly (no int(num1)) or use any
    big-integer library - work digit by digit.

Examples:
    multiply("2", "3") -> "6"
    multiply("123", "456") -> "56088"

Constraints:
    - 1 <= len(num1), len(num2) <= 200
    - digits only
    - no leading zeros except the number 0 itself

Target complexity: O(m * n) time, O(m + n) space
Hint: Digit i of num1 times digit j of num2 lands in position i + j + 1 of the result array.
"""


def multiply(num1: str, num2: str) -> str:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("2", "3"), "6"),
        (("123", "456"), "56088"),
        (("0", "52"), "0"),
        (("999", "999"), "998001"),
        (("123456789", "987654321"), "121932631112635269"),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = multiply(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  multiply{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

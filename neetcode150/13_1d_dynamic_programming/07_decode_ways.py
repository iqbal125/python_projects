"""
Decode Ways  [Medium]  LeetCode #91
https://leetcode.com/problems/decode-ways/
Pattern: 1D DP (one-digit / two-digit transitions)

Prompt:
    Letters are encoded as numbers: 'A' -> "1", 'B' -> "2", ..., 'Z' -> "26". Given a
    digit string s, return the number of ways to split it back into letters. A piece
    with a leading zero (like "06") is invalid, and "0" alone maps to nothing. Return 0
    if s cannot be decoded at all.

Examples:
    num_decodings("12") -> 2    # "AB" (1 2) or "L" (12)
    num_decodings("226") -> 3   # 2 2 6, 22 6, 2 26
    num_decodings("06") -> 0

Constraints:
    - 1 <= len(s) <= 100
    - s contains only digits, may contain leading zeros
    - the answer fits in a 32-bit integer

Target complexity: O(n) time, O(1) space
Hint: ways(i) = ways(i-1) if s[i] is a valid single digit, plus ways(i-2) if s[i-1:i+1] is 10..26.
"""


def num_decodings(s: str) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("12",), 2),
        (("226",), 3),
        (("06",), 0),
        (("0",), 0),
        (("10",), 1),
        (("11106",), 2),
        (("2101",), 1),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = num_decodings(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  num_decodings{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

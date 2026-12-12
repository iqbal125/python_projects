"""
Reverse Bits  [Easy]  LeetCode #190
https://leetcode.com/problems/reverse-bits/
Pattern: Bit-by-bit shifting

Prompt:
    Treat the non-negative integer n as a 32-bit unsigned value and reverse the order of
    its 32 bits (bit 0 swaps with bit 31, bit 1 with bit 30, ...). Return the result as
    a non-negative integer.

Examples:
    reverse_bits(43261596) -> 964176192      # 0b00000010100101000001111010011100 -> 0b00111001011110000010100101000000
    reverse_bits(4294967293) -> 3221225471   # 0xFFFFFFFD -> 0xBFFFFFFF

Constraints:
    - 0 <= n <= 2^32 - 1
    - always exactly 32 bits (leading zeros matter)

Target complexity: O(32) = O(1) time, O(1) space
Hint: Pop the lowest bit of n and push it onto the result 32 times.
"""


def reverse_bits(n: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((43261596,), 964176192),
        ((4294967293,), 3221225471),
        ((0,), 0),
        ((1,), 2147483648),
        ((2147483648,), 1),
        ((4294967295,), 4294967295),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = reverse_bits(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  reverse_bits{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

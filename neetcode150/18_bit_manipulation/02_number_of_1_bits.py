"""
Number of 1 Bits  [Easy]  LeetCode #191
https://leetcode.com/problems/number-of-1-bits/
Pattern: Bit tricks (n & (n - 1) clears the lowest set bit)

Prompt:
    Given a non-negative integer n (treat it as a 32-bit unsigned value), return how
    many of its bits are 1 (its Hamming weight). Don't just call bin(n).count("1") or
    int.bit_count - practise the bit manipulation.

Examples:
    hamming_weight(11) -> 3            # 0b1011
    hamming_weight(128) -> 1           # 0b10000000
    hamming_weight(4294967293) -> 31   # 0xFFFFFFFD

Constraints:
    - 0 <= n <= 2^32 - 1

Target complexity: O(number of set bits) time, O(1) space
Hint: Each n &= n - 1 removes exactly one 1-bit.
"""


def hamming_weight(n: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((11,), 3),
        ((128,), 1),
        ((2147483645,), 30),
        ((4294967293,), 31),
        ((4294967295,), 32),
        ((0,), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = hamming_weight(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  hamming_weight{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

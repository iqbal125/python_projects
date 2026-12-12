"""
Sum of Two Integers  [Medium]  LeetCode #371
https://leetcode.com/problems/sum-of-two-integers/
Pattern: Bitwise addition (XOR for sum, AND+shift for carry) with 32-bit masking

Prompt:
    Return a + b WITHOUT using the + or - operators (or sum()). Inputs can be negative;
    the result must be a normal (possibly negative) Python int, as if computed with
    32-bit two's-complement integers.

Examples:
    get_sum(1, 2) -> 3
    get_sum(2, 3) -> 5
    get_sum(-1, 1) -> 0

Constraints:
    - -1000 <= a, b <= 1000

Target complexity: O(1) time (at most 32 carry rounds), O(1) space
Hint: Python ints are unbounded - mask to 32 bits each round, then convert back if bit 31 is set.
"""


def get_sum(a: int, b: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((1, 2), 3),
        ((2, 3), 5),
        ((-1, 1), 0),
        ((-5, -7), -12),
        ((-2, 3), 1),
        ((1000, -1000), 0),
        ((-1000, 1), -999),
        ((0, 0), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = get_sum(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  get_sum{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

"""
Counting Bits  [Easy]  LeetCode #338
https://leetcode.com/problems/counting-bits/
Pattern: DP on bits (reuse answers for smaller numbers)

Prompt:
    Given n, return a list ans of length n + 1 where ans[i] is the number of 1 bits in
    the binary form of i, for every i from 0 to n.

Examples:
    count_bits(2) -> [0, 1, 1]
    count_bits(5) -> [0, 1, 1, 2, 1, 2]

Constraints:
    - 0 <= n <= 10^5
    - aim for a single O(n) pass

Target complexity: O(n) time, O(1) extra space (besides output)
Hint: bits(i) = bits(i >> 1) + (i & 1).
"""


def count_bits(n: int) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((2,), [0, 1, 1]),
        ((5,), [0, 1, 1, 2, 1, 2]),
        ((0,), [0]),
        ((8,), [0, 1, 1, 2, 1, 2, 2, 3, 1]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = count_bits(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  count_bits{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

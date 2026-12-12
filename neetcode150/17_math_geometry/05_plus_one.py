"""
Plus One  [Easy]  LeetCode #66
https://leetcode.com/problems/plus-one/
Pattern: Digit arithmetic with carry

Prompt:
    A non-negative integer is given as a list of its decimal digits, most significant
    first, with no leading zeros (except the number 0 itself). Return the digit list of
    that number plus one.

Examples:
    plus_one([1, 2, 3]) -> [1, 2, 4]
    plus_one([9]) -> [1, 0]

Constraints:
    - 1 <= len(digits) <= 100
    - 0 <= digits[i] <= 9
    - no leading zeros

Target complexity: O(n) time, O(1) extra space (O(n) when a new digit is needed)
Hint: Walk from the end: a 9 becomes 0 and the carry moves left; anything else just increments.
"""


def plus_one(digits: list[int]) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3],), [1, 2, 4]),
        (([4, 3, 2, 1],), [4, 3, 2, 2]),
        (([9],), [1, 0]),
        (([9, 9, 9],), [1, 0, 0, 0]),
        (([0],), [1]),
        (([1, 9, 9],), [2, 0, 0]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = plus_one(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  plus_one{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

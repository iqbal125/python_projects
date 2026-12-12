"""
Letter Combinations of a Phone Number  [Medium]  LeetCode #17
https://leetcode.com/problems/letter-combinations-of-a-phone-number/
Pattern: Backtracking (one digit per level)

Prompt:
    Each digit 2-9 maps to letters as on a phone keypad:
      2: abc  3: def  4: ghi  5: jkl  6: mno  7: pqrs  8: tuv  9: wxyz
    Given a string of such digits, return every letter string the digits could
    spell (one letter per digit, in order). Empty input -> []. Any order is fine
    (tests sort).

Examples:
    letter_combinations("23") -> ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    letter_combinations("") -> []
    letter_combinations("2") -> ["a", "b", "c"]

Constraints:
    - 0 <= len(digits) <= 4
    - Each digit is in '2'..'9'

Target complexity: O(4^n * n) time, O(n) recursion depth
Hint: Recurse over digit positions, appending each possible letter for the current digit.
"""


def letter_combinations(digits: str) -> list[str]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("23",), ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]),
        (("",), []),
        (("2",), ["a", "b", "c"]),
        (("7",), ["p", "q", "r", "s"]),
        (("92",), ["wa", "wb", "wc", "xa", "xb", "xc", "ya", "yb", "yc", "za", "zb", "zc"]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = letter_combinations(*args)
            ok = sorted(got) == sorted(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  letter_combinations{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

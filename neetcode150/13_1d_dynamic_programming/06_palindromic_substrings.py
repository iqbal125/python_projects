"""
Palindromic Substrings  [Medium]  LeetCode #647
https://leetcode.com/problems/palindromic-substrings/
Pattern: Expand around center (counting)

Prompt:
    Return how many substrings of s are palindromes. Substrings at different positions
    count separately even when they contain the same characters.

Examples:
    count_substrings("abc") -> 3   # "a", "b", "c"
    count_substrings("aaa") -> 6   # three "a", two "aa", one "aaa"

Constraints:
    - 1 <= len(s) <= 1000
    - s contains lowercase English letters

Target complexity: O(n^2) time, O(1) space
Hint: Expand from each of the 2n-1 centers and count every successful expansion.
"""


def count_substrings(s: str) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("abc",), 3),
        (("aaa",), 6),
        (("a",), 1),
        (("abba",), 6),
        (("racecar",), 10),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = count_substrings(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  count_substrings{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

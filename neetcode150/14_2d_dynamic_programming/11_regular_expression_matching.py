"""
Regular Expression Matching  [Hard]  LeetCode #10
https://leetcode.com/problems/regular-expression-matching/
Pattern: 2D DP / memoized recursion

Prompt:
    Implement a tiny regex matcher. The pattern p may contain lowercase letters, '.'
    (matches any single character) and '*' (matches zero or more copies of the element
    right before it). The match must cover the ENTIRE string s, not just part of it.
    Return True if p matches s.

Examples:
    is_match("aa", "a") -> False
    is_match("aa", "a*") -> True
    is_match("ab", ".*") -> True

Constraints:
    - 1 <= len(s) <= 20
    - 1 <= len(p) <= 20
    - s: lowercase letters; p: lowercase, '.', '*'
    - every '*' is preceded by a valid character

Target complexity: O(m * n) time, O(m * n) space
Hint: Look ahead: if p[j+1] == '*', either skip 'x*' entirely or consume one char of s and stay.
"""


def is_match(s: str, p: str) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("aa", "a"), False),
        (("aa", "a*"), True),
        (("ab", ".*"), True),
        (("aab", "c*a*b"), True),
        (("mississippi", "mis*is*p*."), False),
        (("ab", ".*c"), False),
        (("aaa", "a*a"), True),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_match(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_match{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

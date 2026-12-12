"""
Longest Palindromic Substring  [Medium]  LeetCode #5
https://leetcode.com/problems/longest-palindromic-substring/
Pattern: Expand around center

Prompt:
    Given a string s, return a longest contiguous substring of s that reads the same
    forwards and backwards. If several have the maximum length, any one of them is
    accepted.

Examples:
    longest_palindrome("babad") -> "bab"   # "aba" is also accepted
    longest_palindrome("cbbd") -> "bb"

Constraints:
    - 1 <= len(s) <= 1000
    - s contains only digits and English letters

Target complexity: O(n^2) time, O(1) space
Hint: Every palindrome has a center - a single char or a gap between two chars. Grow outward.
"""


def longest_palindrome(s: str) -> str:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        # expected = set of acceptable answers
        (("babad",), {"bab", "aba"}),
        (("cbbd",), {"bb"}),
        (("a",), {"a"}),
        (("ac",), {"a", "c"}),
        (("forgeeksskeegfor",), {"geeksskeeg"}),
        (("aaaa",), {"aaaa"}),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = longest_palindrome(*args)
            ok = got in expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  longest_palindrome{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

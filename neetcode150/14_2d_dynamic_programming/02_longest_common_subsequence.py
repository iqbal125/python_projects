"""
Longest Common Subsequence  [Medium]  LeetCode #1143
https://leetcode.com/problems/longest-common-subsequence/
Pattern: 2D DP over two strings

Prompt:
    Given two strings, return the length of the longest sequence of characters that
    appears as a subsequence (same order, gaps allowed) in both. Return 0 if they share
    nothing.

Examples:
    longest_common_subsequence("abcde", "ace") -> 3   # "ace"
    longest_common_subsequence("abc", "def") -> 0

Constraints:
    - 1 <= len(text1), len(text2) <= 1000
    - lowercase English letters only

Target complexity: O(m * n) time, O(min(m, n)) space possible
Hint: If the current chars match, extend the diagonal; otherwise take the best of dropping one char.
"""


def longest_common_subsequence(text1: str, text2: str) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("abcde", "ace"), 3),
        (("abc", "abc"), 3),
        (("abc", "def"), 0),
        (("a", "a"), 1),
        (("bsbininm", "jmjkbkjkv"), 1),
        (("oxcpqrsvwf", "shmtulqrypy"), 2),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = longest_common_subsequence(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  longest_common_subsequence{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

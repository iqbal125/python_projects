"""
Word Break  [Medium]  LeetCode #139
https://leetcode.com/problems/word-break/
Pattern: 1D DP over prefixes

Prompt:
    Given a string s and a list of dictionary words, return True if s can be cut into a
    sequence of one or more dictionary words (words may be reused any number of times),
    otherwise False.

Examples:
    word_break("leetcode", ["leet", "code"]) -> True
    word_break("applepenapple", ["apple", "pen"]) -> True
    word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) -> False

Constraints:
    - 1 <= len(s) <= 300
    - 1 <= len(word_dict) <= 1000
    - 1 <= len(word) <= 20
    - all strings are lowercase letters; dictionary words are unique

Target complexity: O(n^2 * m) time (or O(n * k * m) with word lengths), O(n) space
Hint: dp[i] is True if some word ends at i and dp[i - len(word)] is True.
"""


def word_break(s: str, word_dict: list[str]) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("leetcode", ["leet", "code"]), True),
        (("applepenapple", ["apple", "pen"]), True),
        (("catsandog", ["cats", "dog", "sand", "and", "cat"]), False),
        (("a", ["b"]), False),
        (("aaaaaaa", ["aaaa", "aaa"]), True),
        (("cars", ["car", "ca", "rs"]), True),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = word_break(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  word_break{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

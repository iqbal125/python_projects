"""
Longest Substring Without Repeating Characters  [Medium]  LeetCode #3
https://leetcode.com/problems/longest-substring-without-repeating-characters/
Pattern: Sliding window + hash set/map

Prompt:
    Return the length of the longest contiguous substring of `s` in which no character
    occurs more than once.

Examples:
    length_of_longest_substring("abcabcbb") -> 3   # "abc"
    length_of_longest_substring("bbbbb") -> 1
    length_of_longest_substring("pwwkew") -> 3   # "wke" (substring, not subsequence)

Constraints:
    - 0 <= len(s) <= 5 * 10^4
    - s may contain letters, digits, symbols and spaces

Target complexity: O(n) time, O(min(n, alphabet)) space
Hint: Grow the window on the right; when a repeat enters, shrink from the left until it's gone.
"""


def length_of_longest_substring(s: str) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (('abcabcbb',), 3),
        (('bbbbb',), 1),
        (('pwwkew',), 3),
        (('',), 0),
        ((' ',), 1),
        (('dvdf',), 3),
        (('abba',), 2),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = length_of_longest_substring(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  length_of_longest_substring{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

"""
Distinct Subsequences  [Hard]  LeetCode #115
https://leetcode.com/problems/distinct-subsequences/
Pattern: 2D DP over two strings

Prompt:
    Given strings s and t, count how many distinct ways you can delete characters from s
    (keeping the rest in order) so that what remains equals t. Two ways differ if they
    keep a different set of positions.

Examples:
    num_distinct("rabbbit", "rabbit") -> 3
    num_distinct("babgbag", "bag") -> 5

Constraints:
    - 1 <= len(s), len(t) <= 1000
    - English letters only
    - the answer fits in a 32-bit signed integer

Target complexity: O(m * n) time, O(n) space
Hint: When s[i] == t[j] you can either use that char of s or skip it; otherwise you must skip it.
"""


def num_distinct(s: str, t: str) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("rabbbit", "rabbit"), 3),
        (("babgbag", "bag"), 5),
        (("a", "b"), 0),
        (("aaa", "a"), 3),
        (("abc", "abcd"), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = num_distinct(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  num_distinct{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

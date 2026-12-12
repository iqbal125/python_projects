"""
Edit Distance  [Medium]  LeetCode #72
https://leetcode.com/problems/edit-distance/
Pattern: 2D DP (Levenshtein distance)

Prompt:
    Return the minimum number of single-character operations needed to turn word1 into
    word2. Allowed operations: insert a character, delete a character, or replace a
    character.

Examples:
    min_distance("horse", "ros") -> 3
    min_distance("intention", "execution") -> 5

Constraints:
    - 0 <= len(word1), len(word2) <= 500
    - lowercase English letters

Target complexity: O(m * n) time, O(min(m, n)) space possible
Hint: If the last chars match, no cost; otherwise 1 + min(insert, delete, replace) subproblems.
"""


def min_distance(word1: str, word2: str) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("horse", "ros"), 3),
        (("intention", "execution"), 5),
        (("", "abc"), 3),
        (("abc", ""), 3),
        (("abc", "abc"), 0),
        (("", ""), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = min_distance(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  min_distance{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

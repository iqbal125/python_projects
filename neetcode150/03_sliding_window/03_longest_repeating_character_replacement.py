"""
Longest Repeating Character Replacement  [Medium]  LeetCode #424
https://leetcode.com/problems/longest-repeating-character-replacement/
Pattern: Sliding window + letter counts

Prompt:
    `s` contains only uppercase English letters. You may change at most `k` of its
    characters into any other uppercase letter. Return the length of the longest
    substring that can be turned into a run of one repeated letter.

Examples:
    character_replacement("ABAB", 2) -> 4
    character_replacement("AABABBA", 1) -> 4

Constraints:
    - 1 <= len(s) <= 10^5
    - s is uppercase English letters only
    - 0 <= k <= len(s)

Target complexity: O(n) time, O(26) space
Hint: A window works when (window length - count of its most common letter) <= k.
"""


def character_replacement(s: str, k: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (('ABAB', 2), 4),
        (('AABABBA', 1), 4),
        (('A', 0), 1),
        (('ABCDE', 1), 2),
        (('AAAA', 0), 4),
        (('ABBB', 2), 4),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = character_replacement(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  character_replacement{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

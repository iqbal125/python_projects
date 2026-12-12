"""
Permutation in String  [Medium]  LeetCode #567
https://leetcode.com/problems/permutation-in-string/
Pattern: Fixed-size sliding window + letter counts

Prompt:
    Return True if some contiguous substring of `s2` is a rearrangement (permutation) of
    `s1`; otherwise return False.

Examples:
    check_inclusion("ab", "eidbaooo") -> True   # "ba"
    check_inclusion("ab", "eidboaoo") -> False

Constraints:
    - 1 <= len(s1), len(s2) <= 10^4
    - Both strings are lowercase English letters

Target complexity: O(len(s2)) time, O(26) space
Hint: Slide a window of length len(s1) across s2 and compare letter counts as you go.
"""


def check_inclusion(s1: str, s2: str) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (('ab', 'eidbaooo'), True),
        (('ab', 'eidboaoo'), False),
        (('adc', 'dcda'), True),
        (('abc', 'ab'), False),
        (('a', 'a'), True),
        (('hello', 'ooolleoooleh'), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = check_inclusion(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  check_inclusion{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

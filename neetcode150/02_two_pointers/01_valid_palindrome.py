"""
Valid Palindrome  [Easy]  LeetCode #125
https://leetcode.com/problems/valid-palindrome/
Pattern: Two pointers (converging)

Prompt:
    Return True if the string `s` reads the same forwards and backwards once you
    lowercase it and throw away every character that isn't a letter or a digit. An empty
    result counts as a palindrome.

Examples:
    is_palindrome("A man, a plan, a canal: Panama") -> True
    is_palindrome("race a car") -> False
    is_palindrome(" ") -> True

Constraints:
    - 1 <= len(s) <= 2 * 10^5
    - s consists of printable ASCII characters

Target complexity: O(n) time, O(1) space
Hint: Walk two pointers inward from both ends, skipping anything that isn't alphanumeric.
"""


def is_palindrome(s: str) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (('A man, a plan, a canal: Panama',), True),
        (('race a car',), False),
        ((' ',), True),
        (('0P',), False),
        (('ab_a',), True),
        (("Madam, I'm Adam",), True),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_palindrome(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_palindrome{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

"""
Valid Parenthesis String  [Medium]  LeetCode #678
https://leetcode.com/problems/valid-parenthesis-string/
Pattern: Greedy range of open counts

Prompt:
    s contains only '(', ')' and '*'. Each '*' may stand for '(' or ')' or nothing.
    Return True if some choice of replacements makes s a balanced parenthesis string
    (every '(' closed by a later ')', and no ')' without a matching earlier '(').

Examples:
    check_valid_string("()") -> True
    check_valid_string("(*)") -> True
    check_valid_string("(*))") -> True

Constraints:
    - 1 <= len(s) <= 100
    - s[i] is '(', ')' or '*'

Target complexity: O(n) time, O(1) space
Hint: Track the minimum and maximum number of unmatched '(' possible so far.
"""


def check_valid_string(s: str) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("()",), True),
        (("(*)",), True),
        (("(*))",), True),
        ((")(",), False),
        (("(((*)",), False),
        (("*",), True),
        (("**((",), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = check_valid_string(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  check_valid_string{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

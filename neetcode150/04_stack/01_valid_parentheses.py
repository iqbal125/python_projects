"""
Valid Parentheses  [Easy]  LeetCode #20
https://leetcode.com/problems/valid-parentheses/
Pattern: Stack

Prompt:
    `s` contains only the characters ( ) [ ] { }. Return True if it is well-formed:
    every opening bracket is closed by the same kind of bracket, brackets close in the
    correct nested order, and no closing bracket appears without a matching opener.

Examples:
    is_valid("()[]{}") -> True
    is_valid("(]") -> False
    is_valid("([)]") -> False

Constraints:
    - 1 <= len(s) <= 10^4
    - s consists only of '()[]{}'

Target complexity: O(n) time, O(n) space
Hint: The most recently opened bracket must be the first one closed.
"""


def is_valid(s: str) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (('()',), True),
        (('()[]{}',), True),
        (('(]',), False),
        (('([)]',), False),
        (('{[]}',), True),
        (('(',), False),
        ((']',), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_valid(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_valid{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

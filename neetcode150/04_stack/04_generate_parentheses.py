"""
Generate Parentheses  [Medium]  LeetCode #22
https://leetcode.com/problems/generate-parentheses/
Pattern: Backtracking (stack of open counts)

Prompt:
    Given `n`, return every well-formed (balanced) string made of exactly `n` pairs of
    parentheses. Any order is fine.

Examples:
    generate_parenthesis(3) -> ["((()))", "(()())", "(())()", "()(())", "()()()"]
    generate_parenthesis(1) -> ["()"]

Constraints:
    - 1 <= n <= 8

Target complexity: O(4^n / sqrt(n)) time (the Catalan number of results), O(n) recursion depth
Hint: Add '(' while you have some left; add ')' only when it wouldn't exceed the '(' placed so far.
"""


def generate_parenthesis(n: int) -> list[str]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((1,), ['()']),
        ((2,), ['(())', '()()']),
        ((3,), ['((()))', '(()())', '(())()', '()(())', '()()()']),
        ((4,), ['(((())))', '((()()))', '((())())', '((()))()', '(()(()))', '(()()())', '(()())()', '(())(())', '(())()()', '()((()))', '()(()())', '()(())()', '()()(())', '()()()()']),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = generate_parenthesis(*args)
            ok = got is not None and sorted(got) == sorted(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  generate_parenthesis{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

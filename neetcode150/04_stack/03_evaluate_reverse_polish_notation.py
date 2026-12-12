"""
Evaluate Reverse Polish Notation  [Medium]  LeetCode #150
https://leetcode.com/problems/evaluate-reverse-polish-notation/
Pattern: Stack

Prompt:
    `tokens` is an arithmetic expression written in Reverse Polish (postfix) notation;
    each token is an integer or one of '+', '-', '*', '/'. Evaluate it and return the
    integer result.

    Division truncates toward zero, e.g. -7 / 2 == -3 (careful: Python's // floors
    instead). The expression is always valid and never divides by zero.

Examples:
    eval_rpn(["2", "1", "+", "3", "*"]) -> 9    # (2 + 1) * 3
    eval_rpn(["4", "13", "5", "/", "+"]) -> 6   # 4 + (13 / 5)

Constraints:
    - 1 <= len(tokens) <= 10^4
    - Every intermediate result fits in a 32-bit integer

Target complexity: O(n) time, O(n) space
Hint: Push numbers; on an operator pop two values (watch which one is the left operand) and push the result.
"""


def eval_rpn(tokens: list[str]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((['2', '1', '+', '3', '*'],), 9),
        ((['4', '13', '5', '/', '+'],), 6),
        ((['10', '6', '9', '3', '+', '-11', '*', '/', '*', '17', '+', '5', '+'],), 22),
        ((['3'],), 3),
        ((['-7', '2', '/'],), -3),
        ((['7', '-2', '/'],), -3),
        ((['3', '5', '-'],), -2),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = eval_rpn(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  eval_rpn{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

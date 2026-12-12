"""
Palindrome Partitioning  [Medium]  LeetCode #131
https://leetcode.com/problems/palindrome-partitioning/
Pattern: Backtracking over cut positions

Prompt:
    Split string s into pieces so that every piece is a palindrome. Return ALL
    such ways to split it; each way is a list of pieces in left-to-right order.
    The ways may be listed in any order (tests sort the outer list).

Examples:
    partition("aab") -> [["a", "a", "b"], ["aa", "b"]]
    partition("a") -> [["a"]]

Constraints:
    - 1 <= len(s) <= 16
    - s is lowercase English letters

Target complexity: O(n * 2^n) time, O(n) recursion depth
Hint: Try every palindromic prefix as the next piece, then recurse on the remaining suffix.
"""


def partition(s: str) -> list[list[str]]:
    pass


# ---------------------------------------------------------------- tests
def _norm(lists: list[list]) -> list[list]:
    """Outer order does not matter (inner order does), so sort only the outer list."""
    return sorted(list(x) for x in lists)


def run_tests() -> bool:
    cases = [
        (("aab",), [["a", "a", "b"], ["aa", "b"]]),
        (("a",), [["a"]]),
        (("aba",), [["a", "b", "a"], ["aba"]]),
        (("aaa",), [["a", "a", "a"], ["a", "aa"], ["aa", "a"], ["aaa"]]),
        (("ab",), [["a", "b"]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = partition(*args)
            ok = _norm(got) == _norm(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  partition{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

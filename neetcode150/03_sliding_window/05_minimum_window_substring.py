"""
Minimum Window Substring  [Hard]  LeetCode #76
https://leetcode.com/problems/minimum-window-substring/
Pattern: Variable sliding window + need/have counts

Prompt:
    Given strings `s` and `t`, return the shortest contiguous substring of `s` that
    contains every character of `t`, duplicates included (if `t` has two 'a's, the
    window needs at least two). If no window qualifies, return "". When an answer exists
    it is unique.

Examples:
    min_window("ADOBECODEBANC", "ABC") -> "BANC"
    min_window("a", "a") -> "a"
    min_window("a", "aa") -> ""

Constraints:
    - 1 <= len(s), len(t) <= 10^5
    - s and t consist of upper- and lowercase English letters

Target complexity: O(len(s) + len(t)) time, O(alphabet) space
Hint: Expand right until the window is valid, then shrink from the left while it stays valid.
"""


def min_window(s: str, t: str) -> str:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (('ADOBECODEBANC', 'ABC'), 'BANC'),
        (('a', 'a'), 'a'),
        (('a', 'aa'), ''),
        (('ab', 'b'), 'b'),
        (('aa', 'aa'), 'aa'),
        (('aAbB', 'AB'), 'AbB'),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = min_window(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  min_window{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

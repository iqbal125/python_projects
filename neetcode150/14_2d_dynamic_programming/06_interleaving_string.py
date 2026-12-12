"""
Interleaving String  [Medium]  LeetCode #97
https://leetcode.com/problems/interleaving-string/
Pattern: 2D DP over two string prefixes

Prompt:
    Return True if s3 can be formed by interleaving s1 and s2: i.e. s3 uses every
    character of s1 and of s2 exactly once, and the characters from each source keep
    their original relative order.

Examples:
    is_interleave("aabcc", "dbbca", "aadbbcbcac") -> True
    is_interleave("aabcc", "dbbca", "aadbbbaccc") -> False
    is_interleave("", "", "") -> True

Constraints:
    - 0 <= len(s1), len(s2) <= 100
    - 0 <= len(s3) <= 200
    - lowercase English letters

Target complexity: O(m * n) time, O(n) space
Hint: dp[i][j]: can the first i chars of s1 and first j of s2 form the first i+j of s3?
"""


def is_interleave(s1: str, s2: str, s3: str) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("aabcc", "dbbca", "aadbbcbcac"), True),
        (("aabcc", "dbbca", "aadbbbaccc"), False),
        (("", "", ""), True),
        (("a", "", "a"), True),
        (("a", "b", "ab"), True),
        (("ab", "c", "abcd"), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_interleave(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_interleave{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

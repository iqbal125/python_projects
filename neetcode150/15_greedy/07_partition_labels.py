"""
Partition Labels  [Medium]  LeetCode #763
https://leetcode.com/problems/partition-labels/
Pattern: Greedy with last-occurrence map

Prompt:
    Split string s into as many contiguous pieces as possible such that every letter
    appears in at most one piece. Return the list of piece lengths, in order.

Examples:
    partition_labels("ababcbacadefegdehijhklij") -> [9, 7, 8]
    partition_labels("eccbbbbdec") -> [10]

Constraints:
    - 1 <= len(s) <= 500
    - lowercase English letters

Target complexity: O(n) time, O(1) space (26 letters)
Hint: Record each letter's last index; a piece can end once you reach the furthest last-index seen so far.
"""


def partition_labels(s: str) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("ababcbacadefegdehijhklij",), [9, 7, 8]),
        (("eccbbbbdec",), [10]),
        (("a",), [1]),
        (("abc",), [1, 1, 1]),
        (("abca",), [4]),
        (("caedbdedda",), [1, 9]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = partition_labels(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  partition_labels{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

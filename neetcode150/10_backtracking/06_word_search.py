"""
Word Search  [Medium]  LeetCode #79
https://leetcode.com/problems/word-search/
Pattern: Backtracking DFS on grid

Prompt:
    Given an m x n grid of letters and a word, return True if the word can be
    spelled by a path of horizontally/vertically adjacent cells, using each cell
    at most once in that path.

Examples:
    board = [["A","B","C","E"],
             ["S","F","C","S"],
             ["A","D","E","E"]]
    exist(board, "ABCCED") -> True
    exist(board, "SEE") -> True
    exist(board, "ABCB") -> False

Constraints:
    - 1 <= m, n <= 6
    - 1 <= len(word) <= 15
    - Board and word contain only English letters (case-sensitive)

Target complexity: O(m * n * 4^L) time, O(L) recursion depth
Hint: DFS from every cell; temporarily mark a cell visited and un-mark it when backtracking.
"""

import copy


def exist(board: list[list[str]], word: str) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCCED"), True),
        (([["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "SEE"), True),
        (([["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCB"), False),
        (([["a"]], "a"), True),
        (([["a", "b"], ["c", "d"]], "abdc"), True),
        (([["a", "a"]], "aaa"), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = exist(*copy.deepcopy(args))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  exist{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

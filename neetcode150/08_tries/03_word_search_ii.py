"""
Word Search II  [Hard]  LeetCode #212
https://leetcode.com/problems/word-search-ii/
Pattern: Trie + backtracking DFS on grid

Prompt:
    Given an m x n board of lowercase letters and a list of words, return every
    word from the list that can be traced on the board. A word is traced by
    moving between horizontally or vertically adjacent cells; a single cell may
    not be used twice within the same word. Return each found word once, in any
    order (the tests sort before comparing).

Examples:
    board = [["o","a","a","n"],
             ["e","t","a","e"],
             ["i","h","k","r"],
             ["i","f","l","v"]]
    find_words(board, ["oath", "pea", "eat", "rain"]) -> ["eat", "oath"]
    find_words([["a","b"],["c","d"]], ["abcb"]) -> []

Constraints:
    - 1 <= m, n <= 12
    - 1 <= len(words) <= 3 * 10^4, 1 <= len(word) <= 10
    - Words in the list are unique; everything is lowercase

Target complexity: O(m * n * 4^L) worst case, trie prunes heavily
Hint: Put all words in a trie and DFS from each cell, walking the trie alongside the board.
"""

import copy


def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]], ["oath", "pea", "eat", "rain"]), ["eat", "oath"]),
        (([["a", "b"], ["c", "d"]], ["abcb"]), []),
        (([["a"]], ["a"]), ["a"]),
        (([["a", "b"], ["c", "d"]], ["ab", "cb", "ad", "bd", "ac", "ca", "da", "bc", "db", "adcb", "dabc", "abb", "acb"]), ["ab", "ac", "bd", "ca", "db"]),
        (([["a", "a"]], ["aaa"]), []),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = find_words(*copy.deepcopy(args))
            ok = sorted(got) == sorted(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  find_words{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

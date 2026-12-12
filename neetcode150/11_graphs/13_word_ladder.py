"""
Word Ladder  [Hard]  LeetCode #127
https://leetcode.com/problems/word-ladder/
Pattern: BFS over words (wildcard pattern buckets)

Prompt:
    A transformation sequence goes from begin_word to end_word by changing
    exactly ONE letter at a time, where every word after begin_word must be in
    word_list. Return the number of WORDS in the shortest such sequence
    (counting begin_word and end_word), or 0 if none exists.
    begin_word itself need not be in word_list; end_word must be.

Examples:
    ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) -> 5
        # hit -> hot -> dot -> dog -> cog
    ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) -> 0

Constraints:
    - 1 <= len(begin_word) <= 10, all words have the same length
    - 1 <= len(word_list) <= 5000, words are unique lowercase strings
    - begin_word != end_word

Target complexity: O(N * L^2) time (N words of length L), O(N * L) space
Hint: BFS level by level; bucket words by patterns like 'h*t' to find neighbors quickly.
"""

import copy


def ladder_length(begin_word: str, end_word: str, word_list: list[str]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]), 5),
        (("hit", "cog", ["hot", "dot", "dog", "lot", "log"]), 0),
        (("a", "c", ["a", "b", "c"]), 2),
        (("hot", "dog", ["hot", "dog"]), 0),
        (("hot", "dot", ["dot"]), 2),
        (("red", "tax", ["ted", "tex", "red", "tax", "tad", "den", "rex", "pee"]), 4),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = ladder_length(*copy.deepcopy(args))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  ladder_length{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

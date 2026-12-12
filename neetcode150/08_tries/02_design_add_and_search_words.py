"""
Design Add and Search Words Data Structure  [Medium]  LeetCode #211
https://leetcode.com/problems/design-add-and-search-words-data-structure/
Pattern: Trie + DFS for wildcards

Prompt:
    Build a WordDictionary class:
      - WordDictionary()        create an empty structure
      - add_word(word)          store a lowercase word
      - search(word) -> bool    True if some stored word matches word, where
                                each '.' in the query matches any ONE letter.
    A match must have exactly the same length as the query.

Examples:
    wd = WordDictionary()
    wd.add_word("bad"); wd.add_word("dad"); wd.add_word("mad")
    wd.search("pad") -> False
    wd.search("bad") -> True
    wd.search(".ad") -> True
    wd.search("b..") -> True

Constraints:
    - 1 <= len(word) <= 25
    - Added words are lowercase letters; queries are lowercase letters or '.'
    - At most 2 dots per query; up to 10^4 calls

Target complexity: O(L) add; search O(26^dots * L) worst case
Hint: Store words in a trie; on '.', try every child recursively.
"""


class WordDictionary:
    def __init__(self) -> None:
        pass

    def add_word(self, word: str) -> None:
        pass

    def search(self, word: str) -> bool:
        pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    # Each test replays a LeetCode-style op sequence: ops[0] constructs the object.
    tests = [
        (
            ["WordDictionary", "add_word", "add_word", "add_word", "search", "search", "search", "search"],
            [[], ["bad"], ["dad"], ["mad"], ["pad"], ["bad"], [".ad"], ["b.."]],
            [None, None, None, None, False, True, True, True],
        ),
        (
            ["WordDictionary", "add_word", "add_word", "search", "search", "search", "search", "search", "search", "search", "search"],
            [[], ["a"], ["ab"], ["a"], ["a."], ["ab"], [".a"], [".b"], ["ab."], ["."], [".."]],
            [None, None, None, True, True, True, False, True, False, True, True],
        ),
        (
            ["WordDictionary", "search", "add_word", "search", "search"],
            [[], ["."], ["xyz"], ["xy"], ["..."]],
            [None, False, None, False, True],
        ),
    ]
    passed = 0
    for ops, op_args, expected in tests:
        got: list = []
        try:
            obj = WordDictionary(*op_args[0])
            got.append(None)
            for op, a in zip(ops[1:], op_args[1:]):
                got.append(getattr(obj, op)(*a))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {ops}")
        print(f"      args:     {op_args}")
        print(f"      got:      {got!r}")
        print(f"      expected: {expected!r}")
    print(f"\n{passed}/{len(tests)} passed")
    return passed == len(tests)


if __name__ == "__main__":
    run_tests()

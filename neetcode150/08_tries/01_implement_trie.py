"""
Implement Trie (Prefix Tree)  [Medium]  LeetCode #208
https://leetcode.com/problems/implement-trie-prefix-tree/
Pattern: Trie (dict of children + end flag)

Prompt:
    Build a Trie class that stores lowercase words and supports:
      - Trie()                 create an empty trie
      - insert(word)           add word to the trie
      - search(word) -> bool   True only if that exact word was inserted
      - starts_with(prefix) -> bool
                               True if any inserted word begins with prefix

Examples:
    t = Trie()
    t.insert("apple")
    t.search("apple") -> True
    t.search("app") -> False
    t.starts_with("app") -> True
    t.insert("app")
    t.search("app") -> True

Constraints:
    - 1 <= len(word), len(prefix) <= 2000
    - Only lowercase English letters
    - Up to 3 * 10^4 calls in total

Target complexity: O(L) per operation (L = word length), O(total chars) space
Hint: Each node holds a mapping char -> child node and a flag saying 'a word ends here'.
"""


class Trie:
    def __init__(self) -> None:
        pass

    def insert(self, word: str) -> None:
        pass

    def search(self, word: str) -> bool:
        pass

    def starts_with(self, prefix: str) -> bool:
        pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    # Each test replays a LeetCode-style op sequence: ops[0] constructs the object.
    tests = [
        (
            ["Trie", "insert", "search", "search", "starts_with", "insert", "search"],
            [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]],
            [None, None, True, False, True, None, True],
        ),
        (
            ["Trie", "search", "starts_with", "insert", "starts_with", "search", "starts_with"],
            [[], ["a"], ["a"], ["ab"], ["a"], ["a"], ["abc"]],
            [None, False, False, None, True, False, False],
        ),
        (
            ["Trie", "insert", "insert", "search", "search", "starts_with", "starts_with"],
            [[], ["car"], ["cart"], ["car"], ["ca"], ["cart"], ["carts"]],
            [None, None, None, True, False, True, False],
        ),
    ]
    passed = 0
    for ops, op_args, expected in tests:
        got: list = []
        try:
            obj = Trie(*op_args[0])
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

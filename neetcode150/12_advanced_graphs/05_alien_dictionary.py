"""
Alien Dictionary  [Hard]  LeetCode #269
https://leetcode.com/problems/alien-dictionary/
Pattern: Topological sort on letter-order edges

Prompt:
    An alien language uses lowercase English letters in an unknown order. You
    get a list of its words that is claimed to be sorted lexicographically by
    that order. Return a string of all the distinct letters that appear in the
    words, arranged in an order consistent with the sorting. If several orders
    work, return any (the tests validate your answer). If the list cannot be
    sorted under ANY order (a contradiction, or a word followed by its own
    strict prefix, e.g. "abc" before "ab"), return "".

Examples:
    alien_order(["wrt", "wrf", "er", "ett", "rftt"]) -> "wertf"
    alien_order(["z", "x"]) -> "zx"
    alien_order(["z", "x", "z"]) -> ""
    alien_order(["abc", "ab"]) -> ""

Constraints:
    - 1 <= len(words) <= 100
    - 1 <= len(word) <= 100, lowercase letters only

Target complexity: O(total characters) time, O(1) extra space (at most 26 letters)
Hint: Only the first differing letter of each adjacent word pair gives an edge; then topologically sort.
"""


def alien_order(words: list[str]) -> str:
    pass


# ---------------------------------------------------------------- tests
def _consistent(words: list[str], order: str) -> bool:
    """True iff order uses every letter exactly once and words are sorted under it."""
    letters = {ch for w in words for ch in w}
    if len(order) != len(letters) or set(order) != letters:
        return False
    rank = {ch: i for i, ch in enumerate(order)}
    keys = [[rank[ch] for ch in w] for w in words]
    return all(keys[i] <= keys[i + 1] for i in range(len(keys) - 1))


def run_tests() -> bool:
    cases = [
        ((["wrt", "wrf", "er", "ett", "rftt"],), "wertf"),
        ((["z", "x"],), "zx"),
        ((["z", "x", "z"],), ""),
        ((["abc", "ab"],), ""),
        ((["z", "z"],), "z"),
        ((["ab", "adc"],), "abcd"),
        ((["ac", "ab", "zc", "zb"],), "aczb"),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = alien_order(*args)
            # expected "" means impossible; otherwise expected is just one valid example
            ok = got == "" if expected == "" else isinstance(got, str) and _consistent(args[0], got)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  alien_order{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

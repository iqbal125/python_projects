"""
Group Anagrams  [Medium]  LeetCode #49
https://leetcode.com/problems/group-anagrams/
Pattern: Hash map keyed by a canonical signature

Prompt:
    Given a list of strings `strs`, collect the strings that are anagrams of each other
    into groups and return the list of groups. Any order is fine - both the order of the
    groups and the order of strings within a group.

Examples:
    group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
        -> [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
    group_anagrams([""]) -> [[""]]

Constraints:
    - 1 <= len(strs) <= 10^4
    - 0 <= len(strs[i]) <= 100
    - strs[i] contains only lowercase English letters

Target complexity: O(n * k) time, O(n * k) space (k = max word length)
Hint: All anagrams share one canonical key - what could you compute from a word to get it?
"""



# init an empty dict
# key is the sorted anagram, value is the list of words
# at the end, iterate over items and save in new list


def group_anagrams(strs: list[str]) -> list[list[str]]:
    anagram_groups = {}

    for word in strs:
        sorted_word = "".join(sorted(word))

        if sorted_word not in anagram_groups:
            anagram_groups[sorted_word] = []

        anagram_groups[sorted_word].append(word)

    return list(anagram_groups.values())
    



# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((['eat', 'tea', 'tan', 'ate', 'nat', 'bat'],), [['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']]),
        (([''],), [['']]),
        ((['a'],), [['a']]),
        ((['ab', 'ba', 'abc', 'cab', 'bca', 'x'],), [['ab', 'ba'], ['abc', 'bca', 'cab'], ['x']]),
        ((['', '', 'b'],), [['', ''], ['b']]),
        ((['ddddddddddg', 'dgggggggggg'],), [['ddddddddddg'], ['dgggggggggg']]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = group_anagrams(*args)
            ok = got is not None and sorted(sorted(g) for g in got) == sorted(sorted(g) for g in expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  group_anagrams{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

"""
Valid Anagram  [Easy]  LeetCode #242
https://leetcode.com/problems/valid-anagram/
Pattern: Frequency count (hash map / fixed array)

Prompt:
    Given two strings `s` and `t`, return True if `t` is a rearrangement of `s` - that
    is, both use exactly the same characters with exactly the same counts. Otherwise
    return False.

Examples:
    is_anagram("anagram", "nagaram") -> True
    is_anagram("rat", "car") -> False

Constraints:
    - 1 <= len(s), len(t) <= 5 * 10^4
    - s and t contain only lowercase English letters

Target complexity: O(n) time, O(1) space (26-letter alphabet)
Hint: Two strings are anagrams exactly when their character counts match.
"""

# if not same length return 
# sort both t and s then compare


def is_anagram(s: str, t: str) -> bool:
    s_dict = {}
    t_dict = {}

    for i in s:
        s_dict[i] = s_dict.get(i, 0) + 1

    for j in t:
        t_dict[j] = t_dict.get(j, 0) + 1
    
    return s_dict == t_dict


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (('anagram', 'nagaram'), True),
        (('rat', 'car'), False),
        (('a', 'ab'), False),
        (('aacc', 'ccac'), False),
        (('ab', 'ba'), True),
        (('z', 'z'), True),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_anagram(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_anagram{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

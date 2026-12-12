"""
String Patterns

When to use (signals in the problem statement):
    - "Longest palindromic substring", "count palindromic substrings" -> expand around center
    - "Anagram", "permutation of", "same letters" -> character-count signature
    - "Find pattern in text" in O(n + m), "shortest palindrome", "repeated substring"
      -> KMP prefix function
    - "Repeated / duplicate substrings of length L", compare many substrings fast
      -> rolling hash (Rabin-Karp)
Core idea:
    Expand around center: every palindrome has a center (a char or a gap between
    two chars), 2n - 1 centers, expand while ends match.
    Anagram signature: sorted string or a 26-length count tuple as a dict key.
    KMP: pi[i] = length of the longest proper prefix of s[:i+1] that is also a
    suffix; on mismatch, fall back via pi instead of restarting.
    Rolling hash: hash(s[i+1:i+L+1]) computed from hash(s[i:i+L]) in O(1).
Complexity: expand O(n^2) time O(1) space; KMP O(n + m); rolling hash O(n) expected
Common pitfalls:
    - String concatenation in a loop is O(n^2): build a list and "".join it
    - Forgetting even-length palindromes (center between two chars)
    - Rolling hash collisions: verify the actual substring on a hash match
Practice (NeetCode 150): Valid Anagram, Group Anagrams, Valid Palindrome,
    Longest Palindromic Substring, Palindromic Substrings, Encode and Decode Strings;
    (related) Find the Index of the First Occurrence (KMP), Repeated DNA Sequences
"""
from collections import Counter


# ---------------------------------------------------------------------------
# TEMPLATE: expand around center
# ---------------------------------------------------------------------------
def expand(s: str, left: int, right: int) -> tuple[int, int]:
    """Grow while s[left] == s[right]; return the palindrome's [start, end)."""
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1                             # 1. extend outward on both sides
        right += 1
    return left + 1, right                    # 2. last successful window


def longest_palindrome(s: str) -> str:
    best = (0, 0)
    for i in range(len(s)):
        for lo, hi in (expand(s, i, i), expand(s, i, i + 1)):   # odd and even centers
            if hi - lo > best[1] - best[0]:
                best = (lo, hi)
    return s[best[0]:best[1]]


def count_palindromes(s: str) -> int:
    """Each successful expansion step is one more palindrome."""
    count = 0
    for center in range(2 * len(s) - 1):
        left, right = center // 2, center // 2 + center % 2
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
    return count


# ---------------------------------------------------------------------------
# Anagram signatures
# ---------------------------------------------------------------------------
def is_anagram(a: str, b: str) -> bool:
    return Counter(a) == Counter(b)           # or sorted(a) == sorted(b)


def signature(word: str) -> tuple[int, ...]:
    counts = [0] * 26
    for ch in word:
        counts[ord(ch) - ord("a")] += 1
    return tuple(counts)                      # hashable -> usable as dict key


# ---------------------------------------------------------------------------
# KMP prefix function (brief)
# ---------------------------------------------------------------------------
def prefix_function(p: str) -> list[int]:
    pi = [0] * len(p)
    k = 0                                     # length of current matched prefix
    for i in range(1, len(p)):
        while k and p[i] != p[k]:
            k = pi[k - 1]                     # fall back to the next shorter border
        if p[i] == p[k]:
            k += 1
        pi[i] = k
    return pi


def kmp_search(text: str, pattern: str) -> int:
    """Index of first occurrence (like str.find). Trick: run pi on pattern#text."""
    if not pattern:
        return 0
    pi = prefix_function(pattern + "\0" + text)   # separator not in either string
    for i in range(len(pattern) + 1, len(pi)):
        if pi[i] == len(pattern):
            return i - 2 * len(pattern)
    return -1


# ---------------------------------------------------------------------------
# Rolling hash / Rabin-Karp (brief)
# ---------------------------------------------------------------------------
def repeated_substrings(s: str, length: int) -> set[str]:
    """All substrings of a given length that occur more than once."""
    if length > len(s):
        return set()
    base, mod = 131, (1 << 61) - 1
    high = pow(base, length - 1, mod)         # weight of the outgoing char
    h = 0
    for ch in s[:length]:
        h = (h * base + ord(ch)) % mod
    seen: dict[int, list[int]] = {h: [0]}
    found: set[str] = set()
    for i in range(1, len(s) - length + 1):
        h = ((h - ord(s[i - 1]) * high) * base + ord(s[i + length - 1])) % mod   # slide
        sub = s[i:i + length]
        if any(s[j:j + length] == sub for j in seen.get(h, [])):   # verify (collisions)
            found.add(sub)
        seen.setdefault(h, []).append(i)
    return found


if __name__ == "__main__":
    assert longest_palindrome("babad") in ("bab", "aba")
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("a") == "a"
    assert count_palindromes("abc") == 3 and count_palindromes("aaa") == 6
    assert is_anagram("anagram", "nagaram") and not is_anagram("rat", "car")
    assert signature("eat") == signature("tea") != signature("tan")
    assert prefix_function("aabaaab") == [0, 1, 0, 1, 2, 2, 3]
    for text, pat in [("sadbutsad", "sad"), ("leetcode", "leeto"), ("hello", "ll"), ("abc", "")]:
        assert kmp_search(text, pat) == text.find(pat)
    assert repeated_substrings("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT", 10) == {"AAAAACCCCC", "CCCCCAAAAA"}
    assert repeated_substrings("banana", 3) == {"ana"}
    print("26_string_patterns.py: all examples passed")

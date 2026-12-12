"""02 - Strings: slicing, methods, formatting, building.

Strings are immutable sequences of Unicode code points.
"""

import string


def demo_slicing():
    s = "abcdef"
    assert s[0] == "a" and s[-1] == "f"
    assert s[1:4] == "bcd"  # [start, stop)
    assert s[:3] == "abc" and s[3:] == "def"
    assert s[::2] == "ace"  # step
    assert s[::-1] == "fedcba"  # reverse
    assert s[10:] == ""  # slicing never raises IndexError
    # palindrome check
    assert "racecar" == "racecar"[::-1]
    # palindrome ignoring non-alphanumerics and case
    raw = "A man, a plan, a canal: Panama"
    clean = [c.lower() for c in raw if c.isalnum()]
    assert clean == clean[::-1]


def demo_split_join_strip():
    assert "a b  c".split() == ["a", "b", "c"]  # no arg: split on runs of whitespace
    assert "a b  c".split(" ") == ["a", "b", "", "c"]  # explicit sep keeps empties
    assert "a,b,c".split(",", maxsplit=1) == ["a", "b,c"]
    assert "k=v=w".rsplit("=", 1) == ["k=v", "w"]
    assert "a=1".partition("=") == ("a", "=", "1")
    assert "l1\nl2\r\nl3".splitlines() == ["l1", "l2", "l3"]
    assert "-".join(["a", "b", "c"]) == "a-b-c"
    assert "".join(map(str, [1, 2, 3])) == "123"  # join needs strings
    assert "  hi  ".strip() == "hi" and "  hi".lstrip() == "hi"
    assert "xxhixx".strip("x") == "hi"  # strips a SET of chars, not a prefix
    assert "prefix_name".removeprefix("prefix_") == "name"  # 3.9+
    assert "file.py".removesuffix(".py") == "file"


def demo_search():
    s = "hello world"
    assert s.find("o") == 4 and s.rfind("o") == 7
    assert s.find("z") == -1  # find returns -1 ...
    try:
        s.index("z")  # ... index raises ValueError
        raise AssertionError
    except ValueError:
        pass
    assert "wor" in s
    assert s.startswith(("hi", "he")) and s.endswith(("ld", "xx"))  # tuple = any of
    assert s.count("l") == 3 and "aaaa".count("aa") == 2  # non-overlapping
    assert s.replace("l", "L", 2) == "heLLo world"  # optional max count


def demo_char_classes_and_case():
    assert "abc123".isalnum() and "abc".isalpha() and "123".isdigit()
    assert not "12.5".isdigit() and " \t".isspace()
    assert "Hello".lower() == "hello" and "Hello".upper() == "HELLO"
    assert "hello world".title() == "Hello World" and "aBc".swapcase() == "AbC"
    # casefold is aggressive lowercasing for caseless comparison
    assert "Straße".casefold() == "strasse" and "Straße".lower() == "straße"
    assert "abc".islower() and "ABC".isupper()


def demo_fstrings():
    x, pi, n, name = 42, 3.14159, 1234567, "bob"
    assert f"{pi:.2f}" == "3.14"  # precision
    assert f"{x:5d}|" == "   42|"  # width (numbers right-align)
    assert f"{name:<6}|" == "bob   |" and f"{name:>6}|" == "   bob|" and f"{name:^7}|" == "  bob  |"
    assert f"{x:05d}" == "00042"  # zero padding
    assert f"{name:*^7}" == "**bob**"  # custom fill char
    assert f"{n:,}" == "1,234,567" and f"{n:_}" == "1_234_567"  # thousands
    assert f"{0.256:.1%}" == "25.6%"
    assert f"{x:b} {x:x} {x:#x}" == "101010 2a 0x2a"
    assert f"{name!r}" == "'bob'"  # repr()
    assert f"{x=}" == "x=42"  # self-documenting (3.8+), great for debugging
    assert f"{x + 1 = }" == "x + 1 = 43"
    width = 6
    assert f"{x:>{width}}" == "    42"  # nested format spec
    assert f"{{literal}}" == "{literal}"
    assert "{} + {} = {}".format(1, 2, 3) == "1 + 2 = 3"


def demo_building():
    # Strings are immutable: s += c in a loop may be O(n^2). Build a list, join once.
    parts = []
    for i in range(5):
        parts.append(str(i))
    assert "".join(parts) == "01234"
    # mutate characters: convert to list, edit, join
    chars = list("hello")
    chars[0] = "j"
    assert "".join(chars) == "jello"
    assert "ab" * 3 == "ababab"


def demo_char_arithmetic():
    # index of a lowercase letter: 0..25 (handy for 26-slot count arrays)
    assert ord("c") - ord("a") == 2
    counts = [0] * 26
    for c in "banana":
        counts[ord(c) - ord("a")] += 1
    assert counts[0] == 3 and counts[ord("n") - ord("a")] == 2
    # Caesar shift
    shift = lambda c, k: chr((ord(c) - ord("a") + k) % 26 + ord("a"))
    assert "".join(shift(c, 3) for c in "xyz") == "abc"
    # anagram key
    assert tuple(sorted("listen")) == tuple(sorted("silent"))
    # translate / maketrans for bulk char mapping
    assert "hello".translate(str.maketrans("el", "ip")) == "hippo"
    assert "a-b_c".translate(str.maketrans("", "", "-_")) == "abc"  # delete chars


def demo_string_constants():
    assert string.ascii_lowercase == "abcdefghijklmnopqrstuvwxyz"
    assert string.ascii_uppercase[:3] == "ABC"
    assert string.digits == "0123456789"
    assert "!" in string.punctuation
    assert len(string.ascii_letters) == 52


if __name__ == "__main__":
    demo_slicing()
    demo_split_join_strip()
    demo_search()
    demo_char_classes_and_case()
    demo_fstrings()
    demo_building()
    demo_char_arithmetic()
    demo_string_constants()
    print("02_strings: all checks passed")

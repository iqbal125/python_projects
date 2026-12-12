"""
Encode and Decode Strings  [Medium]  LeetCode #271
https://leetcode.com/problems/encode-and-decode-strings/
Pattern: Length-prefix encoding

Prompt:
    Write two functions: `encode` packs a list of strings into one single string, and
    `decode` unpacks that string back into the original list. Strings may contain any
    characters at all (digits, '#', spaces, punctuation) and may be empty, and the list
    itself may be empty - decode(encode(strs)) must equal strs for every input.

    Don't lean on built-in serializers (json, pickle, repr/eval) - design the format
    yourself.

Examples:
    decode(encode(["neet", "code", "love", "you"])) -> ["neet", "code", "love", "you"]
    decode(encode(["", "#", "3#ab"])) -> ["", "#", "3#ab"]
    decode(encode([])) -> []

Constraints:
    - 0 <= len(strs) <= 200
    - 0 <= len(strs[i]) <= 200
    - strs[i] may contain any character

Target complexity: O(total characters) time for both functions
Hint: A plain delimiter breaks if it can appear in the data - what extra info could each string carry?
"""


def encode(strs: list[str]) -> str:
    pass


def decode(s: str) -> list[str]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ["neet", "code", "love", "you"],
        ["we", "say", ":", "yes"],
        [],
        [""],
        ["", ""],
        ["#", "4#ab", "12#", "a#b#c", "##"],
        ["123", "0", " ", "caf\u00e9", "line\nbreak"],
    ]
    passed = 0
    for strs in cases:
        try:
            encoded = encode(strs)
            got = decode(encoded)
            ok = isinstance(encoded, str) and got == strs
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  decode(encode({strs!r})) -> {got!r}")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()

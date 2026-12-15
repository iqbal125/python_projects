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


# simple delimiter will fail because input can be a delimiter 
# use delimiter and the len of the word 


def encode(strs: list[str]) -> str:
    print(strs)
    built_str = ""

    for i in strs:
        len_of_word = len(i)
        delimited_word = f"{len_of_word}#{i}"

        built_str += delimited_word
    
    return built_str

# init 2 pointers, both at 0
# i points at the len of the word 
# j is moved until it finds a # 
# when it finds it j + 1 is the start of the string and i is the end found with the len of the number its on 
# slice the word and add to arr 
# i, is set to the end of the word using the len, and so is j 
# j is moved and continues 

def decode(s: str) -> list[str]:
    print(s)

    list_words = []
    i = 0
    j = i
    counter = 0

    while i < len(s) and counter < 30:
        counter += 1

        if s[j] == "#":
            word_start_index = j + 1
            len_of_word = int(s[i:j])
            word_end_index = word_start_index + len_of_word

            str1 = s[word_start_index:word_end_index]
            print(str1)
            list_words.append(str1)
            i = word_end_index
            j = i
        else:
            j += 1
            
    
    return list_words
        


        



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
        [ "lineexbreak"],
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

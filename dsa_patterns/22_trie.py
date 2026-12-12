"""
Trie (Prefix Tree)

When to use (signals in the problem statement):
    - "Starts with", "prefix", "autocomplete", "search suggestions"
    - Many words searched against the same text/grid (Word Search II)
    - Wildcard search ("." matches any letter)
    - XOR maximization over numbers (binary trie, bit by bit)
Core idea:
    Each node maps a character to a child node and marks whether a word ends there.
    Inserting/searching a word of length L walks L nodes, independent of how many
    words are stored. Shared prefixes share nodes.
Complexity: insert/search/startsWith O(L); space O(total characters)
    Wildcard search worst case O(26^dots * L)
Common pitfalls:
    - Forgetting the end-of-word flag ("app" is a prefix of "apple" but not a word
      unless inserted)
    - Using a fixed 26-array when the alphabet isn't lowercase letters (dict is safer)
    - Word Search II: prune found words from the trie to avoid duplicates / speed up
Practice (NeetCode 150): Implement Trie, Design Add and Search Words Data Structure,
    Word Search II
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class TrieNode:
    children: dict[str, TrieNode] = field(default_factory=dict)
    is_word: bool = False


# ---------------------------------------------------------------------------
# TEMPLATE
# ---------------------------------------------------------------------------
class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:                       # 1. walk/create one node per char
            node = node.children.setdefault(ch, TrieNode())
        node.is_word = True                   # 2. mark the end of a word

    def _walk(self, s: str) -> TrieNode | None:
        node = self.root
        for ch in s:
            if ch not in node.children:       # 3. path breaks -> not present
                return None
            node = node.children[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_word     # must END at a word

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None        # any path is enough


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
class WordDictionary:
    """Add and Search Words: '.' matches any single letter -> DFS on wildcard."""

    def __init__(self) -> None:
        self.root = TrieNode()

    def add_word(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_word = True

    def search(self, word: str) -> bool:
        def dfs(node: TrieNode, i: int) -> bool:
            if i == len(word):
                return node.is_word
            ch = word[i]
            if ch == ".":                     # branch into every child
                return any(dfs(child, i + 1) for child in node.children.values())
            child = node.children.get(ch)
            return child is not None and dfs(child, i + 1)
        return dfs(self.root, 0)


def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    """Word Search II: one DFS over the grid guided by a trie of all words."""
    root = TrieNode()
    word_at: dict[int, str] = {}              # id(node) -> word ending there
    for w in words:
        node = root
        for ch in w:
            node = node.children.setdefault(ch, TrieNode())
        node.is_word = True
        word_at[id(node)] = w

    rows, cols = len(board), len(board[0])
    found: list[str] = []

    def dfs(r: int, c: int, parent: TrieNode) -> None:
        ch = board[r][c]
        node = parent.children.get(ch)
        if node is None:
            return                            # no word continues this way -> prune
        if node.is_word:
            found.append(word_at[id(node)])
            node.is_word = False              # avoid reporting twice
        board[r][c] = "#"                     # mark visited on the path
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, node)
        board[r][c] = ch                      # unmark (backtrack)
        if not node.children and not node.is_word:
            del parent.children[ch]           # prune exhausted branch

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)
    return found


def autocomplete(words: list[str], prefix: str) -> list[str]:
    """All words with a prefix, in lexicographic order."""
    trie = Trie()
    for w in words:
        trie.insert(w)
    start = trie._walk(prefix)
    out: list[str] = []

    def collect(node: TrieNode, path: str) -> None:
        if node.is_word:
            out.append(path)
        for ch in sorted(node.children):
            collect(node.children[ch], path + ch)

    if start:
        collect(start, prefix)
    return out


if __name__ == "__main__":
    t = Trie()
    t.insert("apple")
    assert t.search("apple") and not t.search("app") and t.starts_with("app")
    t.insert("app")
    assert t.search("app")
    wd = WordDictionary()
    for w in ("bad", "dad", "mad"):
        wd.add_word(w)
    assert not wd.search("pad") and wd.search("bad") and wd.search(".ad") and wd.search("b..")
    assert not wd.search("b...")
    board = [list("oaan"), list("etae"), list("ihkr"), list("iflv")]
    assert sorted(find_words(board, ["oath", "pea", "eat", "rain"])) == ["eat", "oath"]
    assert autocomplete(["car", "card", "care", "dog", "cat"], "car") == ["car", "card", "care"]
    print("22_trie.py: all examples passed")

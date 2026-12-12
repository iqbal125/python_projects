"""
In-Memory File System  [Medium]
Concepts: Composite pattern (Directory contains Files/Directories), tree traversal, path parsing, error semantics

Prompt:
    "Design an in-memory file system supporting mkdir, ls, addContentToFile and
    readContentFromFile (LeetCode 588 style), then extend it with delete and size."

Requirements:
    Paths are absolute, '/'-separated, e.g. "/a/b/c". "/" is the root.
    1. ls(path):
         - directory -> sorted list of its child names
         - file -> [file name]
         - missing -> FileNotFoundError
    2. mkdir(path): create the directory and any missing parents (like mkdir -p).
       Existing directory is fine (no-op). If any component is a file ->
       NotADirectoryError.
    3. add_content_to_file(path, content): create the file if missing
       (creating missing parent directories), otherwise APPEND content.
       If path is a directory -> IsADirectoryError.
    4. read_content_from_file(path) -> content. Missing -> FileNotFoundError;
       directory -> IsADirectoryError.
    5. rm(path): delete a file or a directory recursively. Missing ->
       FileNotFoundError; rm("/") -> ValueError.
    6. size(path): file -> len(content); directory -> total size of all files
       below it.

Out of scope / assumptions:
    - Relative paths, "..", symlinks, permissions, file metadata.

Follow-ups (discuss or extend):
    - Add `mv` / `cp`; add permissions & owners.
    - Cache directory sizes; how do you keep them correct on writes? (update
      ancestors on each write: O(depth))
    - Concurrency: lock per node vs a global RW lock; lock ordering on mv.
    - find(path, predicate) with a Visitor / generator-based traversal.

Suggested entities (try first without peeking!):
    Node (ABC)            - name, size()
    File(Node)            - content
    Directory(Node)       - children: dict[str, Node]
    FileSystem            - path resolution + public API
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Node(ABC):
    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def size(self) -> int:
        """File: len(content). Directory: sum of children's sizes."""


class File(Node):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        raise NotImplementedError

    def size(self) -> int:
        raise NotImplementedError


class Directory(Node):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        raise NotImplementedError

    def size(self) -> int:
        raise NotImplementedError


class FileSystem:
    def __init__(self) -> None:
        raise NotImplementedError

    def ls(self, path: str) -> list[str]:
        raise NotImplementedError

    def mkdir(self, path: str) -> None:
        raise NotImplementedError

    def add_content_to_file(self, path: str, content: str) -> None:
        raise NotImplementedError

    def read_content_from_file(self, path: str) -> str:
        raise NotImplementedError

    def rm(self, path: str) -> None:
        raise NotImplementedError

    def size(self, path: str) -> int:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    def expect(exc: type[Exception], fn) -> None:  # type: ignore[no-untyped-def]
        try:
            fn()
            raise AssertionError(f"expected {exc.__name__}")
        except exc:
            pass

    fs = FileSystem()
    assert fs.ls("/") == []

    fs.mkdir("/a/b/c")
    assert fs.ls("/") == ["a"]
    assert fs.ls("/a/b") == ["c"]
    fs.mkdir("/a/b/c")  # idempotent

    fs.add_content_to_file("/a/b/c/d", "hello")
    assert fs.ls("/a/b/c") == ["d"]
    assert fs.ls("/a/b/c/d") == ["d"]  # file -> its own name
    assert fs.read_content_from_file("/a/b/c/d") == "hello"
    fs.add_content_to_file("/a/b/c/d", " world")  # append
    assert fs.read_content_from_file("/a/b/c/d") == "hello world"

    fs.add_content_to_file("/x/y.txt", "abc")  # creates missing parent /x
    fs.mkdir("/a/zeta")
    fs.mkdir("/a/alpha")
    assert fs.ls("/") == ["a", "x"]
    assert fs.ls("/a") == ["alpha", "b", "zeta"]  # sorted

    assert fs.size("/a/b/c/d") == 11
    assert fs.size("/") == 14
    assert fs.size("/a/alpha") == 0

    expect(FileNotFoundError, lambda: fs.ls("/nope"))
    expect(FileNotFoundError, lambda: fs.read_content_from_file("/a/b/missing"))
    expect(IsADirectoryError, lambda: fs.read_content_from_file("/a/b"))
    expect(IsADirectoryError, lambda: fs.add_content_to_file("/a/b", "x"))
    expect(NotADirectoryError, lambda: fs.mkdir("/a/b/c/d/e"))  # d is a file

    fs.rm("/a/b")
    assert fs.ls("/a") == ["alpha", "zeta"]
    expect(FileNotFoundError, lambda: fs.read_content_from_file("/a/b/c/d"))
    assert fs.size("/") == 3
    fs.rm("/x/y.txt")
    assert fs.ls("/x") == []
    expect(FileNotFoundError, lambda: fs.rm("/x/y.txt"))
    expect(ValueError, lambda: fs.rm("/"))
    print("file system scenario passed")


if __name__ == "__main__":
    run_scenario()

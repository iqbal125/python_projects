"""13 - Files, pathlib, JSON, CSV, in-memory IO, fast stdin."""

import csv
import io
import json
import sys
import tempfile
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path


def demo_pathlib(tmp: Path):
    p = tmp / "sub" / "notes.txt"  # `/` joins paths portably
    assert p.name == "notes.txt" and p.stem == "notes" and p.suffix == ".txt"
    assert p.parent.name == "sub" and p.with_suffix(".md").name == "notes.md"
    p.parent.mkdir(parents=True, exist_ok=True)  # mkdir -p
    p.write_text("line1\nline2\n", encoding="utf-8")  # always pass an encoding
    assert p.exists() and p.is_file() and p.parent.is_dir()
    assert p.read_text(encoding="utf-8").splitlines() == ["line1", "line2"]
    (tmp / "sub" / "a.py").touch()
    assert sorted(x.name for x in (tmp / "sub").glob("*.py")) == ["a.py"]
    assert len(list(tmp.rglob("*"))) == 3  # recursive: sub/, notes.txt, a.py
    assert p.stat().st_size > 0
    (tmp / "sub" / "a.py").unlink()  # delete file


def demo_open(tmp: Path):
    path = tmp / "data.txt"
    # `with` guarantees close; "w" truncates, "a" appends, "x" fails if exists, "b" binary
    with open(path, "w", encoding="utf-8") as f:
        f.write("alpha\n")
        f.writelines(["beta\n", "gamma\n"])
        print("delta", file=f)
    with open(path, "a", encoding="utf-8") as f:
        f.write("epsilon\n")
    # iterate lines lazily (memory-friendly for huge files)
    with open(path, encoding="utf-8") as f:
        lines = [line.rstrip("\n") for line in f]
    assert lines == ["alpha", "beta", "gamma", "delta", "epsilon"]
    with open(path, encoding="utf-8") as f:
        assert f.readline() == "alpha\n" and f.read(4) == "beta"
    with open(path, "rb") as f:
        assert f.read(5) == b"alpha"


@dataclass
class Event:
    name: str
    when: date


def demo_json(tmp: Path):
    data = {"name": "amy", "tags": ["a", "b"], "active": True, "score": None}
    s = json.dumps(data)
    assert s == '{"name": "amy", "tags": ["a", "b"], "active": true, "score": null}'
    assert json.loads(s) == data
    pretty = json.dumps(data, indent=2, sort_keys=True)
    assert pretty.startswith('{\n  "active": true')
    # GOTCHAS: tuples -> lists, int keys -> str keys
    assert json.loads(json.dumps({1: (1, 2)})) == {"1": [1, 2]}
    # default= handles non-serializable types (dates, dataclasses, sets...)
    def enc(o):
        if isinstance(o, date):
            return o.isoformat()
        if isinstance(o, set):
            return sorted(o)
        raise TypeError(f"not serializable: {type(o)}")

    ev = Event("launch", date(2024, 1, 2))
    assert json.dumps(asdict(ev), default=enc) == '{"name": "launch", "when": "2024-01-02"}'
    assert json.dumps({"s": {3, 1}}, default=enc) == '{"s": [1, 3]}'
    # file round-trip: dump/load (no "s")
    f = tmp / "d.json"
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(data, fh)
    with open(f, encoding="utf-8") as fh:
        assert json.load(fh) == data
    try:
        json.loads("{bad}")
        raise AssertionError
    except json.JSONDecodeError:  # subclass of ValueError
        pass


def demo_csv(tmp: Path):
    f = tmp / "people.csv"
    rows = [{"name": "amy", "age": "30"}, {"name": "bob, jr", "age": "25"}]
    # newline="" is required for csv on all platforms (avoids blank lines on Windows)
    with open(f, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["name", "age"])
        w.writeheader()
        w.writerows(rows)
    with open(f, newline="", encoding="utf-8") as fh:
        got = list(csv.DictReader(fh))  # values are always strings
    assert got == rows
    assert sum(int(r["age"]) for r in got) == 55
    # plain reader/writer for list rows; quoting of commas handled automatically
    buf = io.StringIO()
    csv.writer(buf).writerow(["a,b", 1])
    assert buf.getvalue() == '"a,b",1\r\n'
    assert next(csv.reader(io.StringIO('"a,b",1'))) == ["a,b", "1"]


def demo_stringio():
    # file-like object in memory: great for tests and building big outputs
    out = io.StringIO()
    for i in range(3):
        out.write(f"{i}\n")
    assert out.getvalue() == "0\n1\n2\n"
    inp = io.StringIO("x\ny\n")
    assert [line.strip() for line in inp] == ["x", "y"]
    b = io.BytesIO(b"\x00\x01")
    assert b.read() == b"\x00\x01"


def demo_fast_stdin():
    """Competitive-programming input: read everything at once, parse tokens."""
    fake = "3\n1 2\n3 4\n5 6\n"
    old = sys.stdin
    sys.stdin = io.TextIOWrapper(io.BytesIO(fake.encode()))
    try:
        # Pattern 1: whole input as tokens (fastest, ignores line structure)
        data = sys.stdin.buffer.read().split()  # bytes tokens; int(b"12") works
        it = iter(data)
        n = int(next(it))
        pairs = [(int(next(it)), int(next(it))) for _ in range(n)]
    finally:
        sys.stdin = old
    assert pairs == [(1, 2), (3, 4), (5, 6)]

    # Pattern 2: line-by-line with a fast readline
    sys.stdin = io.StringIO(fake)
    try:
        input_ = sys.stdin.readline  # bind once; much faster than input() in loops
        n = int(input_())
        rows = [list(map(int, input_().split())) for _ in range(n)]
    finally:
        sys.stdin = old
    assert rows == [[1, 2], [3, 4], [5, 6]]
    # Output: collect into a list and write once:  sys.stdout.write("\n".join(map(str, ans)))


if __name__ == "__main__":
    # TemporaryDirectory cleans up everything when the block exits
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        demo_pathlib(tmp)
        demo_open(tmp)
        demo_json(tmp)
        demo_csv(tmp)
    assert not Path(d).exists()
    demo_stringio()
    demo_fast_stdin()
    print("13_files_json_and_io: all checks passed")

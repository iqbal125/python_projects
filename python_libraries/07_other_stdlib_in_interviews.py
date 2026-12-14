"""07 - Other standard-library tools that come up in interviews.

math, operator, string, re, datetime, statistics, random, dataclasses/enum, and
sortedcontainers (third-party, but preinstalled on LeetCode; demoed only if installed).
"""

import math
import operator
import random
import re
import statistics
import string
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from enum import Enum


# =========================================================================== math

def demo_math():
    assert math.gcd(12, 18) == 6 and math.lcm(4, 6) == 12
    assert math.isqrt(17) == 4  # exact integer sqrt; int(math.sqrt(n)) can be off for huge n
    assert math.comb(5, 2) == 10 and math.perm(5, 2) == 20  # nCr, nPr
    assert math.prod([2, 3, 4]) == 24
    assert math.ceil(7 / 2) == 4 and -(-7 // 2) == 4  # integer ceil without floats
    assert math.inf > 10**100 and -math.inf < -(10**100)  # sentinels for min/max tracking
    assert math.isclose(0.1 + 0.2, 0.3)  # never == on floats

    def is_perfect_square(n: int) -> bool:
        return n >= 0 and math.isqrt(n) ** 2 == n

    assert is_perfect_square(49) and not is_perfect_square(50)

    MOD = 10**9 + 7  # "return the answer modulo 1e9+7"
    assert pow(2, 10, MOD) == 1024  # fast modular exponentiation (3-arg pow)
    assert (3 * pow(3, -1, MOD)) % MOD == 1  # modular inverse (3.8+)


# =========================================================================== operator
# Faster, clearer than small lambdas for keys and reductions.

def demo_operator():
    rows = [("bob", 25, "NY"), ("amy", 31, "LA"), ("cat", 25, "SF")]
    by_age_then_name = sorted(rows, key=operator.itemgetter(1, 0))  # == lambda r: (r[1], r[0])
    assert [r[0] for r in by_age_then_name] == ["bob", "cat", "amy"]

    @dataclass
    class Emp:
        name: str
        salary: int

    emps = [Emp("a", 3), Emp("b", 9), Emp("c", 5)]
    assert max(emps, key=operator.attrgetter("salary")).name == "b"

    ops = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}

    def eval_rpn(tokens: list[str]) -> int:
        stack: list[int] = []
        for tok in tokens:
            if tok in ops:
                b, a = stack.pop(), stack.pop()
                stack.append(int(ops[tok](a, b)))  # int() truncates toward zero, as RPN expects
            else:
                stack.append(int(tok))
        return stack[0]

    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert eval_rpn(["4", "13", "5", "/", "+"]) == 6
    assert eval_rpn(["-7", "2", "/"]) == -3  # -7 // 2 would give -4 (floor) — a classic bug


# =========================================================================== string

def demo_string():
    assert string.ascii_lowercase[:3] == "abc" and string.digits == "0123456789"
    # index of a letter: ord(ch) - ord('a'), the usual 26-slot count array
    counts = [0] * 26
    for ch in "hello":
        counts[ord(ch) - ord("a")] += 1
    assert counts[ord("l") - ord("a")] == 2

    def caesar(s: str, k: int) -> str:
        lower = string.ascii_lowercase
        table = str.maketrans(lower, lower[k:] + lower[:k])  # translate is one C-level pass
        return s.translate(table)

    assert caesar("xyz", 3) == "abc"
    assert "Hello, World!".translate(str.maketrans("", "", string.punctuation)) == "Hello World"


# =========================================================================== re
# Interview uses: parsing logs/inputs, tokenizing, validating simple formats.

LOG_LINE = re.compile(r"(?P<ip>\d+\.\d+\.\d+\.\d+) - \[(?P<ts>[^\]]+)\] \"(?P<method>[A-Z]+) (?P<path>\S+)\" (?P<status>\d{3})")


def demo_regex():
    line = '10.0.0.1 - [12/Dec/2026:10:00:01] "GET /api/users" 200'
    m = LOG_LINE.match(line)
    assert m and m["method"] == "GET" and m["path"] == "/api/users" and int(m["status"]) == 200

    assert re.findall(r"\d+", "a1b22c333") == ["1", "22", "333"]
    assert re.split(r"[,\s]+", "a, b  c,d") == ["a", "b", "c", "d"]
    assert re.sub(r"\s+", " ", "too    many   spaces") == "too many spaces"
    assert re.fullmatch(r"[a-z0-9_]{3,16}", "user_42")  # fullmatch: whole string must match

    def is_palindrome(s: str) -> bool:  # Valid Palindrome: keep alphanumerics only
        cleaned = re.sub(r"[^a-z0-9]", "", s.lower())
        return cleaned == cleaned[::-1]

    assert is_palindrome("A man, a plan, a canal: Panama")


# =========================================================================== datetime
# Interval / scheduling questions sometimes use real timestamps.

def demo_datetime():
    start = datetime(2026, 12, 12, 9, 30)
    end = start + timedelta(hours=1, minutes=45)
    assert end.strftime("%H:%M") == "11:15"
    assert (end - start).total_seconds() == 6300
    assert datetime.fromisoformat("2026-12-12T09:30:00") == start
    assert (date(2026, 12, 25) - date(2026, 12, 12)).days == 13
    assert date(2026, 12, 12).weekday() == 5  # Monday=0 ... Saturday=5

    def overlaps(a: tuple[datetime, datetime], b: tuple[datetime, datetime]) -> bool:
        return a[0] < b[1] and b[0] < a[1]  # half-open intervals [start, end)

    meeting = (start, end)
    assert overlaps(meeting, (end - timedelta(minutes=1), end + timedelta(hours=1)))
    assert not overlaps(meeting, (end, end + timedelta(hours=1)))  # touching is not overlapping


# =========================================================================== statistics / random

def demo_statistics_random():
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    assert statistics.mean(data) == 5 and statistics.median(data) == 4.5
    assert statistics.mode(data) == 4 and statistics.pstdev(data) == 2.0

    rng = random.Random(42)  # seeded instance: reproducible tests, doesn't touch global state
    sample = rng.sample(range(100), 5)
    assert len(set(sample)) == 5
    # random.choice / shuffle / randint are common in "design a randomized set" questions


# =========================================================================== dataclasses + enum
# Quick, readable records for design-flavored coding questions.

class Status(Enum):
    PENDING = "pending"
    DONE = "done"


@dataclass(order=True)
class Task:
    priority: int
    name: str = field(compare=False)  # excluded from ordering -> sorts by priority only
    status: Status = field(default=Status.PENDING, compare=False)
    tags: list[str] = field(default_factory=list, compare=False)  # never a mutable default


def demo_dataclass_enum():
    tasks = [Task(3, "c"), Task(1, "a"), Task(2, "b")]
    assert [t.name for t in sorted(tasks)] == ["a", "b", "c"]
    tasks[0].status = Status.DONE
    assert Status("done") is Status.DONE and tasks[0].status.value == "done"


# =========================================================================== sortedcontainers (optional)
# `pip install sortedcontainers`. Available on LeetCode. SortedList gives O(log n)
# add/remove/index — what bisect.insort can't (insort is O(n) because of the shift).

def demo_sortedcontainers():
    try:
        from sortedcontainers import SortedList
    except ImportError:
        print("  (sortedcontainers not installed; skipping its demo)")
        return
    sl = SortedList([5, 1, 3])
    sl.add(2)
    sl.remove(5)
    assert list(sl) == [1, 2, 3] and sl.bisect_left(2) == 1 and sl[-1] == 3


if __name__ == "__main__":
    demo_math()
    demo_operator()
    demo_string()
    demo_regex()
    demo_datetime()
    demo_statistics_random()
    demo_dataclass_enum()
    demo_sortedcontainers()
    print("07_other_stdlib_in_interviews: all checks passed")

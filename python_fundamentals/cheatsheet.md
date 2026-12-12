# Python Interview Cheatsheet

Quick reference for the Python language itself. Every source file runs on its own: `python 05_collections.py`.
Algorithm patterns are in `../dsa_patterns/` and OOP design patterns are in `../low_level_design/`.

| # | File | Topic |
|---|------|-------|
| 01 | [01_builtin_functions.py](01_builtin_functions.py) | sorted/min/max keys, zip, enumerate, divmod, pow, ord/chr, base conversion |
| 02 | [02_strings.py](02_strings.py) | slicing, split/join, f-strings, char arithmetic |
| 03 | [03_lists_and_tuples.py](03_lists_and_tuples.py) | slicing, copies, 2D grids, unpacking, sort stability |
| 04 | [04_dicts_and_sets.py](04_dicts_and_sets.py) | get/setdefault, merging, set ops, frozenset keys |
| 05 | [05_collections.py](05_collections.py) | Counter, defaultdict, deque, OrderedDict (LRU), namedtuple |
| 06 | [06_heapq_and_bisect.py](06_heapq_and_bisect.py) | heaps, max-heap, tie-breakers, bisect |
| 07 | [07_itertools_and_functools.py](07_itertools_and_functools.py) | combinatorics, accumulate, groupby, cache, cmp_to_key |
| 08 | [08_comprehensions_generators_iterators.py](08_comprehensions_generators_iterators.py) | comprehensions, yield, iterator protocol |
| 09 | [09_functions_closures_decorators.py](09_functions_closures_decorators.py) | params, closures, decorators |
| 10 | [10_classes_and_dataclasses.py](10_classes_and_dataclasses.py) | dunders, dataclass, Enum, ABC/Protocol |
| 11 | [11_typing.py](11_typing.py) | type hints, generics, Protocol, TypedDict |
| 12 | [12_exceptions_and_context_managers.py](12_exceptions_and_context_managers.py) | try/except/else/finally, contextmanager |
| 13 | [13_files_json_and_io.py](13_files_json_and_io.py) | pathlib, json, csv, fast stdin |
| 14 | [14_concurrency_and_async.py](14_concurrency_and_async.py) | threads, pools, GIL, asyncio |
| 15 | [15_gotchas.py](15_gotchas.py) | common traps |
| 16 | [16_math_and_numbers.py](16_math_and_numbers.py) | math, MOD arithmetic, bit tricks |
| 17 | [17_error_handling_patterns.py](17_error_handling_patterns.py) | error-handling patterns: hierarchy, `raise from`, retry/backoff, fallbacks, Result values, ExceptionGroup, async errors, rollback |

## Idioms you'll write often

| Need | Snippet | Source |
|------|---------|--------|
| Sort by multiple keys (desc, then asc) | `sorted(xs, key=lambda p: (-p.score, p.name))` | [01](01_builtin_functions.py) |
| Custom comparator | `sorted(xs, key=functools.cmp_to_key(cmp))` | [07](07_itertools_and_functools.py) |
| Argmax | `max(range(len(a)), key=a.__getitem__)` | [01](01_builtin_functions.py) |
| Max/min of possibly empty | `max(xs, default=0)` | [01](01_builtin_functions.py) |
| First match or default | `next((x for x in xs if pred(x)), None)` | [01](01_builtin_functions.py) |
| Count chars | `Counter(s)`; `Counter(s).most_common(k)` | [05](05_collections.py) |
| Count without Counter | `d[k] = d.get(k, 0) + 1` | [04](04_dicts_and_sets.py) |
| Anagram check / key | `Counter(a) == Counter(b)`; `tuple(sorted(w))` | [05](05_collections.py), [04](04_dicts_and_sets.py) |
| Dict of lists (graph adjacency) | `g = defaultdict(list); g[u].append(v)` | [05](05_collections.py) |
| Group by key | `d.setdefault(k, []).append(v)` | [04](04_dicts_and_sets.py) |
| 2D grid init | `[[0] * cols for _ in range(rows)]`, **never** `[[0]*cols]*rows` | [03](03_lists_and_tuples.py) |
| 4-neighbors | `for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):` | [03](03_lists_and_tuples.py) |
| Transpose / rotate 90° clockwise | `list(zip(*m))` / `[list(r) for r in zip(*m[::-1])]` | [03](03_lists_and_tuples.py) |
| Flatten one level | `[x for row in m for x in row]` / `chain.from_iterable(m)` | [08](08_comprehensions_generators_iterators.py) |
| Flatten arbitrary depth | recursive generator with `yield from` | [08](08_comprehensions_generators_iterators.py) |
| Queue (BFS) | `q = deque([start]); q.popleft(); q.append(x)` | [05](05_collections.py) |
| Sliding window buffer | `deque(maxlen=k)` | [05](05_collections.py) |
| Min-heap | `heapify(h)`, `heappush(h, x)`, `heappop(h)`, peek `h[0]` | [06](06_heapq_and_bisect.py) |
| Max-heap | push `-x`, pop `-heappop(h)` (3.14 adds `heappush_max`) | [06](06_heapq_and_bisect.py) |
| Heap of objects | `heappush(h, (prio, next(counter), obj))` | [06](06_heapq_and_bisect.py) |
| Top k | `heapq.nlargest(k, xs, key=...)` or a size-k min-heap | [06](06_heapq_and_bisect.py) |
| Binary search in sorted list | `i = bisect_left(a, x); found = i < len(a) and a[i] == x` | [06](06_heapq_and_bisect.py) |
| Count of x in sorted list | `bisect_right(a, x) - bisect_left(a, x)` | [06](06_heapq_and_bisect.py) |
| LRU cache | `OrderedDict` + `move_to_end(k)` + `popitem(last=False)` | [05](05_collections.py) |
| Memoize recursion | `@functools.cache` (+ `sys.setrecursionlimit(10**6)`) | [07](07_itertools_and_functools.py) |
| Prefix sums | `pre = list(accumulate(a, initial=0)); pre[j] - pre[i]` | [07](07_itertools_and_functools.py) |
| Run-length encoding | `[(k, len(list(g))) for k, g in groupby(s)]` | [07](07_itertools_and_functools.py) |
| All subsets | `chain.from_iterable(combinations(s, r) for r in range(len(s)+1))` | [07](07_itertools_and_functools.py) |
| Adjacent pairs | `itertools.pairwise(xs)` (3.10+) | [07](07_itertools_and_functools.py) |
| Reverse string / palindrome | `s[::-1]`; `s == s[::-1]` | [02](02_strings.py) |
| Palindrome, alnum only | `t = [c.lower() for c in s if c.isalnum()]; t == t[::-1]` | [02](02_strings.py) |
| Build string | `parts.append(x)` … `"".join(parts)` (not `s +=` in a loop) | [02](02_strings.py) |
| Letter index | `ord(c) - ord('a')`; back: `chr(i + ord('a'))` | [02](02_strings.py) |
| Dedupe, keep order | `list(dict.fromkeys(xs))` | [04](04_dicts_and_sets.py) |
| Invert dict / value→index | `{v: k for k, v in d.items()}` / `{v: i for i, v in enumerate(a)}` | [04](04_dicts_and_sets.py) |
| Merge dicts | `a \| b` (right wins), `a \|= b` | [04](04_dicts_and_sets.py) |
| Delete while iterating | `for k in list(d):` or rebuild with a comprehension | [04](04_dicts_and_sets.py) |
| Swap | `a, b = b, a`; `arr[i], arr[j] = arr[j], arr[i]` | [03](03_lists_and_tuples.py) |
| Head/tail unpack | `first, *rest = xs` | [03](03_lists_and_tuples.py) |
| Infinity sentinel | `best = float('inf')` / `math.inf` | [16](16_math_and_numbers.py) |
| Integer ceil division | `-(-a // b)` | [16](16_math_and_numbers.py) |
| Mod arithmetic | `MOD = 10**9 + 7`; `pow(b, e, MOD)`; inverse `pow(a, -1, MOD)` | [16](16_math_and_numbers.py) |
| Exact integer sqrt | `math.isqrt(n)` | [16](16_math_and_numbers.py) |
| Popcount / low bit | `n.bit_count()`; `n & -n`; clear it with `n & (n-1)` | [01](01_builtin_functions.py), [16](16_math_and_numbers.py) |
| Base conversion | `int('ff', 16)`, `bin(n)[2:]`, `f"{n:08b}"` | [01](01_builtin_functions.py) |
| Fast input | `data = sys.stdin.buffer.read().split()` / `input = sys.stdin.readline` | [13](13_files_json_and_io.py) |
| Immutable record | `@dataclass(frozen=True)` (hashable) / `namedtuple` | [10](10_classes_and_dataclasses.py) |
| Make objects sortable | `@dataclass(order=True)` or `__lt__` + `@total_ordering` | [10](10_classes_and_dataclasses.py), [07](07_itertools_and_functools.py) |

## f-string formatting ([02](02_strings.py))

| Spec | Result | Spec | Result |
|------|--------|------|--------|
| `f"{3.14159:.2f}"` | `3.14` | `f"{42:05d}"` | `00042` |
| `f"{'ab':>5}"` | `   ab` | `f"{'ab':*^6}"` | `**ab**` |
| `f"{1234567:,}"` | `1,234,567` | `f"{0.256:.1%}"` | `25.6%` |
| `f"{42:b}"` / `{42:x}` | `101010` / `2a` | `f"{x=}"` | `x=42` |

## Time complexity (CPython, average case)

| Operation | list | dict / set | deque | heapq | sorted list + bisect |
|-----------|------|-----------|-------|-------|----------------------|
| index `a[i]` | O(1) | — | O(n) in the middle | — | O(1) |
| append / pop at end | O(1)* | — | O(1) | push/pop O(log n) | — |
| insert / pop at front | O(n) | — | O(1) | — | — |
| `x in c` | O(n) | O(1) | O(n) | O(n) | O(log n) |
| insert / delete key | O(n) | O(1) | — | — | O(n) (`insort`) |
| min / max | O(n) | O(n) | O(n) | O(1) peek min | O(1) at ends |
| sort | O(n log n), stable | — | — | heapify O(n) | — |
| slice `a[i:j]` / copy | O(j-i) / O(n) | copy O(n) | — | — | — |

\* amortized. String concat in a loop can be O(n²); `"".join` is O(n).

## Gotchas ([15](15_gotchas.py))

| Trap | Fix / fact |
|------|-----------|
| `def f(x, acc=[])` shares the list across calls | `acc=None` then `if acc is None: acc = []` |
| `[[0]*n]*m` aliases rows | list comprehension |
| `res.append(path)` in backtracking | `res.append(path[:])` |
| `-7 // 2 == -4`, `-7 % 2 == 1` | truncate toward zero with `int(a / b)` |
| `0.1 + 0.2 != 0.3` | `math.isclose`, `Fraction`, `Decimal("0.1")` |
| `round(2.5) == 2` (banker's rounding) | `Decimal.quantize(..., ROUND_HALF_UP)` |
| `x is 257` | use `==`. Save `is` for `None` |
| `lambda: i` inside a loop | `lambda i=i: i` |
| `x += 1` on an enclosing variable gives UnboundLocalError | `nonlocal x` / `global x` |
| `nums.sort()` returns `None` | use `sorted(nums)` when you need the result |
| removing from a list while iterating over it | iterate over a copy or build a new list |
| `if x:` when 0 or "" are valid values | `if x is not None:` |
| `t[0] += [1]` on a tuple raises **and** mutates | don't do it |
| recursion depth over 1000 | `sys.setrecursionlimit`, or an iterative stack |
| `defaultdict[k]` read inserts k | `k in d` / `d.get(k)` |
| `{}` is an empty dict | `set()` |
| generators are single-use | rebuild them or materialize with `list(...)` |

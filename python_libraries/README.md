# Python Libraries in Interviews

Most strong interview solutions come from picking the right built-in tool, not from clever
code. Each file here starts from typical interview problems and shows the library solution, usually next to
the hand-rolled version, with asserts proving they agree.

`../python_fundamentals/` 05–07 walk through each module's API; this directory is about
**when to reach for it**.

| File | Covers |
| --- | --- |
| [01_collections_in_interviews.py](01_collections_in_interviews.py) | `Counter` (anagrams, top-k, ransom note), `defaultdict` (grouping, graphs), `deque` (BFS, sliding window max, moving average), `OrderedDict` (LRU cache) |
| [02_heapq_in_interviews.py](02_heapq_in_interviews.py) | top-k, max-heap via negation, k-way merge, tie-breakers, running median, meeting rooms, Dijkstra |
| [03_bisect_in_interviews.py](03_bisect_in_interviews.py) | lower/upper bound, count in range, closest value, time-based lookup, sorted inserts, LIS in O(n log n), `key=`, binary search on the answer |
| [04_itertools_in_interviews.py](04_itertools_in_interviews.py) | `combinations`/`product`/`permutations`, `groupby` (run-length), `accumulate` (prefix sums, running min), `pairwise`, `islice`, `chain`, `zip_longest` |
| [05_functools_in_interviews.py](05_functools_in_interviews.py) | `@cache` for top-down DP (word break, edit distance, coin change), `cmp_to_key`, `reduce`, `partial`, `total_ordering` |
| [06_writing_efficient_python.py](06_writing_efficient_python.py) | slow vs fast patterns, **timed on your machine** (set vs list lookups, deque vs `pop(0)`, `join`, `any`, hoisting work out of loops) |
| [07_other_stdlib_in_interviews.py](07_other_stdlib_in_interviews.py) | `math`, `operator`, `string`, `re`, `datetime`, `statistics`, `random`, `dataclasses`/`enum`, `sortedcontainers` |

```powershell
python python_libraries/06_writing_efficient_python.py
```

## Reach-for table

| The problem says… | Reach for | Why |
| --- | --- | --- |
| count, frequency, anagram, "can build X from Y" | `Counter` | one pass, `==` and `-` on counts |
| group by, adjacency list | `defaultdict(list)` | no "if key not in" checks |
| BFS, queue, pop from the front | `deque` | `popleft()` is O(1); `list.pop(0)` is O(n) |
| sliding window max/min | `deque` of indices | monotonic deque, O(n) |
| LRU cache | `OrderedDict` | `move_to_end`, `popitem(last=False)` |
| k largest/smallest/closest | `heapq.nlargest` / size-k heap | O(n log k) |
| merge k sorted | `heapq.merge` | lazy, O(N log k) |
| median of a stream | two heaps | O(log n) add, O(1) median |
| shortest path, weighted | `heapq` Dijkstra | |
| sorted data: "first ≥ x", "how many ≤ x" | `bisect_left` / `bisect_right` | O(log n), no off-by-one bugs |
| all pairs / orderings (small n) | `combinations` / `permutations` | brute-force baselines |
| run-length, consecutive groups | `groupby` | sort first to group all equal items |
| prefix sums | `accumulate(xs, initial=0)` | O(1) range sums |
| recursion with overlapping subproblems | `@cache` | brute force → DP in one line |
| custom pairwise ordering | `cmp_to_key` | "largest number" style sorts |
| sorted container with fast insert/delete | `sortedcontainers.SortedList` | O(log n); `insort` is O(n) |

## Talking points that show experience

- Say the complexity of the tool: "`most_common(k)` is O(n log k)", "`insort` is O(n) because of the shift".
- Know the gotchas: `heapq` is min-only; `groupby` needs sorted input; `defaultdict` inserts on read;
  `@cache` args must be hashable and recursion depth is ~1000 by default; tuples in a heap need a tie-breaker.
- Offer the library version first, then: "I can implement this by hand if you'd like to see it."
  Some interviewers want the hand-rolled heap/LRU/binary search: be ready for both.
- Prefer the clearest tool over the cleverest one: `reduce` and nested comprehensions can hurt readability.

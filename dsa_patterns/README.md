# DSA Patterns Reference

Worked, runnable reference implementations of the common interview patterns. Each file has:

1. A docstring header: when to use it, the core idea, complexity, common pitfalls, and related NeetCode 150 problems
2. A generic **TEMPLATE** function with a comment on each step
3. Two to four classic applications
4. A `__main__` block of asserts. Run a file with `python 05_binary_search.py`.

Study a pattern here first, then do the practice problems in `../neetcode150/`.

Run every file:

```bash
for f in dsa_patterns/*.py; do python "$f"; done
```

---

## Pattern recognition cheat table

| Signal in the problem statement | Pattern | File |
|---|---|---|
| Sorted array, pair/triplet sum, palindrome check, in-place removal | Two pointers | `01_two_pointers.py` |
| "Longest/shortest contiguous subarray/substring such that..." | Sliding window | `02_sliding_window.py` |
| Many range-sum queries; "subarray sum equals k" with negatives; range updates | Prefix sum (+ hashmap / difference array) | `03_prefix_sum.py` |
| "Seen before?", duplicates, unsorted pair sum, group equivalent items, frequencies | Hashing | `04_hashing.py` |
| Sorted / rotated input, O(log n), "minimum X such that feasible(X)" | Binary search (on index or answer) | `05_binary_search.py` |
| "Next greater/smaller element", histogram, days until warmer | Monotonic stack | `06_monotonic_stack.py` |
| "Max/min of every window of size k", DP over a sliding range | Monotonic deque | `07_monotonic_deque.py` |
| Linked list: reverse, merge, cycle, middle, nth from end | Dummy node / fast-slow / reversal | `08_linked_list.py` |
| Tree height, diameter, path sums, validate BST, kth smallest | Tree DFS | `09_tree_dfs.py` |
| "Level by level", right side view, zigzag, min depth | Tree BFS | `10_tree_bfs.py` |
| Grid islands, connected components, fewest steps (unweighted), "nearest X" for every cell | Graph BFS/DFS, multi-source BFS | `11_graph_traversal.py` |
| Prerequisites, dependencies, build order, directed cycle detection | Topological sort | `12_topological_sort.py` |
| Dynamic connectivity, "redundant edge", undirected cycle, grouping | Union-Find | `13_union_find.py` |
| Weighted min cost path; "at most K stops"; 0/1 weights | Dijkstra / Bellman-Ford / 0-1 BFS | `14_shortest_paths.py` |
| "Connect all nodes with minimum total cost" | MST (Prim / Kruskal) | `15_minimum_spanning_tree.py` |
| "K largest/closest/most frequent", merge K sorted, running median | Heap | `16_heap_top_k.py` |
| List of [start, end]: merge, insert, rooms needed, remove overlaps | Intervals (sort + sweep) | `17_intervals.py` |
| "Return ALL subsets/permutations/combinations", n <= ~20 | Backtracking | `18_backtracking.py` |
| "Number of ways / min cost / max profit" over a sequence | 1D DP | `19_dynamic_programming_1d.py` |
| Two strings compared, grid paths, capacity/knapsack | 2D DP | `20_dynamic_programming_2d.py` |
| A local best choice is provably safe (max subarray, jump game, scheduling) | Greedy | `21_greedy.py` |
| Prefix queries, autocomplete, wildcard search, many words in a grid | Trie | `22_trie.py` |
| "Appears twice except one", powers of two, no `+`, subsets as masks | Bit manipulation | `23_bit_manipulation.py` |
| Rotate, spiral, set zeroes, neighbor directions | Matrix manipulation | `24_matrix.py` |
| Values in 1..n, missing/duplicate number, O(1) space | Cyclic sort / index marking | `25_cyclic_sort_and_index_marking.py` |
| Palindromic substrings, anagrams, substring search, repeated substrings | String patterns (expand, signature, KMP, rolling hash) | `26_string_patterns.py` |

---

## Big-O cheat sheet for Python built-ins

Average case (CPython). `n` = container size, `k` = size of the argument or slice.

### list

| Operation | Cost | Notes |
|---|---|---|
| `a[i]`, `a[i] = x`, `len(a)` | O(1) | |
| `a.append(x)`, `a.pop()` | O(1) amortized | Use as a stack |
| `a.pop(0)`, `a.insert(0, x)`, `a.pop(i)`, `a.insert(i, x)` | O(n) | Use `deque` for queue operations |
| `x in a`, `a.index(x)`, `a.count(x)`, `a.remove(x)` | O(n) | Linear scan |
| `a[i:j]` (slice copy) | O(k) | Copies the slice |
| `a + b`, `a.extend(b)` | O(len(a)+len(b)) / O(k) | |
| `a.reverse()`, `a[::-1]` | O(n) | |
| `min(a)`, `max(a)`, `sum(a)` | O(n) | |
| `a.sort()`, `sorted(a)` | O(n log n) | Timsort is stable, O(n) on already sorted input |
| `[0] * n` | O(n) | `[[0] * n] * m` aliases rows. Use a comprehension. |

### dict / set

| Operation | Cost | Notes |
|---|---|---|
| `d[k]`, `d[k] = v`, `k in d`, `del d[k]`, `d.get(k)` | O(1) | Worst case O(n) |
| `s.add(x)`, `x in s`, `s.remove(x)`, `s.discard(x)` | O(1) | |
| Iteration, `d.keys()/values()/items()` | O(n) | Dicts keep insertion order |
| `s \| t`, `s & t`, `s - t` | O(len(s)+len(t)), O(min(len(s), len(t))), O(len(s)) | |
| `Counter(iterable)` | O(n) | `most_common(k)` costs O(n log k) |
| `set(list)`, `dict.fromkeys(list)` | O(n) | |

### collections.deque

| Operation | Cost | Notes |
|---|---|---|
| `append`, `appendleft`, `pop`, `popleft` | O(1) | Queue for BFS |
| `dq[0]`, `dq[-1]` | O(1) | |
| `dq[i]` (middle) | O(n) | Not for random access |
| `x in dq`, `dq.remove(x)` | O(n) | |

### heapq (min-heap on a list)

| Operation | Cost | Notes |
|---|---|---|
| `heapq.heapify(a)` | O(n) | In place |
| `heappush`, `heappop`, `heapreplace`, `heappushpop` | O(log n) | |
| `a[0]` (peek min) | O(1) | |
| `nlargest(k, a)`, `nsmallest(k, a)` | O(n log k) | |
| Max-heap | push `-x` | Or use `(-priority, tiebreak, item)` tuples |

### str (immutable)

| Operation | Cost | Notes |
|---|---|---|
| `s[i]`, `len(s)` | O(1) | |
| `s[i:j]` | O(k) | Creates a new string |
| `s + t` | O(len(s)+len(t)) | Concatenating in a loop is O(n^2). Use `"".join(parts)`. |
| `"".join(parts)` | O(total length) | |
| `sub in s`, `s.find(sub)`, `s.count(sub)`, `s.replace(...)` | O(n*m) worst, ~O(n) typical | |
| `s.split()`, `s.strip()`, `s.lower()`, `s[::-1]` | O(n) | |
| `sorted(s)` | O(n log n) | Returns a list |

### Other

| Operation | Cost |
|---|---|
| `bisect.bisect_left/right` | O(log n) |
| `bisect.insort` | O(n), because of the list insert |
| `int.bit_count()` | O(1) for fixed-size ints |
| `functools.cache` lookup | O(1) per call plus hashing of the arguments |
| `itertools.permutations(n)` / `combinations(n, k)` / subsets | O(n!) / O(C(n, k)) / O(2^n) |

---

## Input size and acceptable complexity

Rule of thumb: Python does roughly 10^7 simple operations per second. Assume about 1 second per test.

| Input size `n` | Acceptable complexity | Typical approaches |
|---|---|---|
| n <= 10 | O(n!) | Permutations, brute-force backtracking |
| n <= 20 | O(2^n) | Subsets, bitmask DP, backtracking with pruning |
| n <= 500 | O(n^3) | Floyd-Warshall, triple loops, interval DP |
| n <= 5,000 | O(n^2) | Nested loops, 2D DP, LIS O(n^2) |
| n <= 10^6 | O(n log n) | Sorting, heaps, binary search, divide and conquer |
| n > 10^6 | O(n) or O(log n) | Hashing, two pointers, sliding window, math, binary search on answer |

If the constraints allow a value range up to 10^9 rather than an array that long, binary search on the answer (O(log range)) is usually the intended approach.

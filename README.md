# Python Interview Practice

Everything runs on plain Python 3.12+ (no installs needed), except the FastAPI notes.

| Directory | What it is | How to use it |
| --- | --- | --- |
| [`python_fundamentals/`](python_fundamentals/) | The language: built-ins, strings, collections, heapq/bisect, itertools/functools, classes, typing, error handling, async, gotchas. Start with [`cheatsheet.md`](python_fundamentals/cheatsheet.md). | Read + run. Each file asserts its own examples. |
| [`python_libraries/`](python_libraries/) | Stdlib tools in interview context: `collections`, `heapq`, `bisect`, `itertools`, `functools`, `math`/`re`/`operator`, plus timed slow-vs-fast patterns. [`README.md`](python_libraries/README.md) has a "problem says → reach for" table. | Run + compare the hand-rolled and library versions. |
| [`dsa_patterns/`](dsa_patterns/) | 26 algorithm patterns (two pointers → DP → tries) with a reusable template and worked examples. [`README.md`](dsa_patterns/README.md) has a "signal → pattern" table and Big-O cheat sheet. | Study a pattern before its NeetCode category. |
| [`neetcode150/`](neetcode150/) | All 150 NeetCode problems in 18 categories: paraphrased prompt, examples, constraints, hint, starter function, tests. [`README.md`](neetcode150/README.md) is a checklist. | Implement the stub, run the file until every case prints `PASS`. |
| [`low_level_design/`](low_level_design/) | 20 object-oriented design problems (parking lot, rate limiter, elevator, …) + a runnable design-patterns reference. [`README.md`](low_level_design/README.md) has the interview approach. | Design the classes, fill the skeleton, run the scenario asserts. |
| [`python_notes/fastapi.md`](python_notes/fastapi.md) | FastAPI interview reference: DI, errors, middleware, auth, DB sessions, lifespan, third-party calls, testing. | Read. Snippets need `pip install fastapi httpx`. |

## Suggested order

1. Skim `python_fundamentals/cheatsheet.md` and `15_gotchas.py`, then the reach-for table in `python_libraries/README.md`.
2. For each NeetCode category: read the matching `dsa_patterns/` file → solve the problems.
3. Mix in one `low_level_design/` problem every few days.

```powershell
python neetcode150/01_arrays_hashing/01_contains_duplicate.py
```

```powershell
python dsa_patterns/02_sliding_window.py
```

`misc_old/` is archived material and not part of the practice set.

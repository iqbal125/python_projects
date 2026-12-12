# Low-Level Design (OOD) Interview Practice

Each problem file has an interviewer-style prompt, concrete requirements, follow-ups,
suggested entities, a **starter skeleton** (`raise NotImplementedError`), and a
`run_scenario()` walkthrough with asserts. Fill in the classes until
`python NN_problem.py` prints `... scenario passed`.

- The asserts use only the public API, so you are free to change internals (add
  classes and private helpers). Keep the public method signatures.
- Time-dependent code takes an injectable `clock: Callable[[], float]` so tests
  are deterministic.
- `00_design_patterns.py` is a runnable pattern reference: `python 00_design_patterns.py`.

## A repeatable approach (45-60 min round)

1. **Clarify requirements and scope (5 min).** Ask about core use cases, actors, scale,
   and what's out of scope. Write down 4-6 functional requirements you will deliver.
2. **Identify entities.** Pull the nouns out of the requirements (Vehicle, Spot,
   Ticket...). Separate *value objects* (immutable dataclasses) from *entities* that
   have identity and state.
3. **Relationships and responsibilities.** Who owns whom (composition), who knows whom
   (association), and is-a (use rarely). Give each class one reason to change.
4. **Public API.** Write method signatures with types for the facade/service
   class first (`park(vehicle) -> Ticket`). Decide on errors (custom exceptions).
5. **Pick patterns where variation exists.** Strategy for interchangeable algorithms,
   State for mode-dependent behavior, Observer for notifications, Factory for creation.
   Don't add patterns just to show them.
6. **Concurrency and extensibility.** Where is shared mutable state? Lock scope
   (global vs per-object), atomic check-then-act, idempotency. Show how a new
   type/rule plugs in without editing existing code (Open/Closed).
7. **Walk through a scenario.** Trace one realistic flow through your classes out
   loud, including one failure case. Then code the core path.

## SOLID in one line each

| Principle | One-liner |
|---|---|
| **S**ingle Responsibility | A class has one reason to change (Ticket doesn't compute fees). |
| **O**pen/Closed | Add behavior by adding classes (new strategy), not by editing `if/elif` chains. |
| **L**iskov Substitution | Subclasses must work anywhere the base is expected, without surprises. |
| **I**nterface Segregation | Prefer small, focused interfaces (Protocols) over one fat one. |
| **D**ependency Inversion | Depend on abstractions; inject them (`Bank`, `clock`, `Dice`) rather than constructing concretes inside. |

## Which pattern when

| Situation | Pattern |
|---|---|
| Swappable algorithm (pricing, eviction, rate limiting, dispatch) | Strategy |
| Behavior depends on a mode with explicit transitions (vending, ATM, order) | State (or enum transition table) |
| Many listeners react to events (notifications, pub/sub) | Observer |
| Creation depends on a type/config; hide concrete classes | Factory / registry |
| Exactly one shared instance (config, registry) | Module-level instance (Singleton if you must) |
| Many optional parameters + validation on build | Builder (or kwargs + dataclass) |
| Add cross-cutting behavior (logging, caching, retries) | Decorator |
| Make an incompatible interface fit (third-party SDK) | Adapter |
| Queue / schedule / undo operations | Command |
| Ordered pipeline of handlers (middleware, discounts, approvals) | Chain of Responsibility |
| Tree of part-whole objects (file system, menus) | Composite |
| Vary parts independently instead of subclass explosion | Composition over inheritance |

## Problems

| # | Problem | Difficulty | Key concepts |
|---|---|---|---|
| 00 | [Design patterns reference](00_design_patterns.py) | - | Strategy, Observer, Factory, Singleton, Builder, State, Decorator, Adapter, Command, Chain, ABC/Protocol |
| 01 | [Parking Lot](01_parking_lot.py) | Medium | Strategy (pricing), enums, spot allocation, locking |
| 02 | [Vending Machine](02_vending_machine.py) | Medium | State pattern, custom exceptions |
| 03 | [Elevator System](03_elevator_system.py) | Hard | LOOK scheduling, dispatch Strategy, tick simulation |
| 04 | [Library Management](04_library_management.py) | Medium | Book vs copy, reservation queue, fines, clock |
| 05 | [Rate Limiter](05_rate_limiter.py) | Medium | Token bucket, sliding window log, Strategy, thread-safety |
| 06 | [KV Store with TTL + Transactions](06_kv_store_ttl_transactions.py) | Medium | Nested transaction layers, tombstones, lazy expiry |
| 07 | [LRU / LFU Cache](07_lru_lfu_cache.py) | Medium | Generics, eviction Strategy, O(1) structures |
| 08 | [Tic-Tac-Toe (N x N)](08_tic_tac_toe.py) | Easy | O(1) win check with counters, validation |
| 09 | [Snake and Ladder](09_snake_and_ladder.py) | Easy | Dice Protocol (DI), board validation, turns |
| 10 | [Splitwise](10_splitwise.py) | Medium | Split Strategies, integer cents, debt simplification |
| 11 | [Logger](11_logger.py) | Easy | Levels, multiple sinks, registry, fault isolation |
| 12 | [Pub/Sub Broker](12_pubsub_broker.py) | Medium | Observer, dead letters, ordering; ack follow-up |
| 13 | [In-Memory File System](13_file_system.py) | Medium | Composite, path resolution, error semantics |
| 14 | [Movie Ticket Booking](14_movie_ticket_booking.py) | Hard | Seat holds with expiry, all-or-nothing, concurrency |
| 15 | [Hotel Reservation](15_hotel_reservation.py) | Medium | Half-open date ranges, overlap, room assignment |
| 16 | [ATM](16_atm.py) | Medium | State machine, Bank interface, greedy dispensing, atomicity |
| 17 | [Shopping Cart + Discounts](17_shopping_cart_discounts.py) | Medium | Strategy + Chain (ordered rules), atomic checkout |
| 18 | [URL Shortener (service)](18_url_shortener.py) | Easy | Base62, code-gen Strategy, repository, TTL |
| 19 | [Task Scheduler](19_task_scheduler.py) | Hard | Heap ordering, recurring jobs, lazy cancel, failures |
| 20 | [Chess](20_chess.py) | Hard | Piece polymorphism, sliding moves, check by simulation |

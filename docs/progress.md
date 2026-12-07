# Fluent Python Mastery — Progress Tracker

**Book:** *Fluent Python, 2nd Edition* (Luciano Ramalho)  
**Project:** Document Chunker (`chunker/`)  
**Quality Gate:** `uv run pytest && uv run ruff check && uv run mypy .`

---

## Overall Progress

| Stage | Chapter | Status | Project Component | Notes |
|---|---|---|---|---|
| 1 | **Ch 1 — The Python Data Model** | ✅ Done | `chunker/models.py` (`Chunk`, `Document`) | Sequence protocol, `__repr__`, `__eq__`/`NotImplemented`, `@dataclass(frozen=True)`, `@overload`, defensive copy |
| 2 | **Ch 2 — An Array of Sequences** | 🔜 Next | Text slicing, sliding windows, sequence unpacking | Listcomps/genexps, tuple unpacking, `slice` objects, mutability |
| 3 | **Ch 3 — Dictionaries and Sets** | ⬜ Pending | Metadata mappings, deduplication, token/chunk stats | `defaultdict`, `Counter`, hashing & immutability, set ops |
| 4 | **Ch 17 — Iterators & Generators** | ⬜ Pending | Lazy streaming chunking pipeline | Iterable vs iterator, `yield`, `yield from`, `itertools` |
| 5 | **Ch 7 — Functions as First-Class Objects** | ⬜ Pending | Pluggable chunking strategies | Higher-order functions, callables, `functools.partial` |
| 6 | **Ch 9 — Decorators and Closures** | ⬜ Pending | Timing, logging, caching, validation wrappers | Closures, `nonlocal`, `functools.wraps`, `lru_cache` |
| 7 | **Ch 18 — `with`, `match`, and `else` Blocks** | ⬜ Pending | Resource-safe readers & format routing | Context managers (`__enter__`/`__exit__`, `@contextmanager`), structural pattern matching |

---

## Completed Milestones

### ✅ Stage 1: Chapter 1 — The Python Data Model (2026-12-07)
- **Code:** [chunker/models.py](file:///Users/viethungnguyen/engineering-project/chunker/models.py), [tests/test_chunker_models.py](file:///Users/viethungnguyen/engineering-project/tests/test_chunker_models.py)
- **Verified:** `pytest` (6/6 passed), `ruff check` (0 errors), `mypy .` (strict mode, 0 errors)
- **Concepts practiced:**
  - Special methods (`__len__`, `__getitem__`, `__repr__`, `__eq__`) and Python's fallback chains
  - `NotImplemented` return value vs exceptions in `__eq__`
  - `@dataclass(frozen=True)` for immutable, hashable value objects
  - Defensive copying in `__init__` to prevent aliasing bugs
  - `@overload` for narrowing `int | slice` return types under `mypy --strict`
  - 4-question testing mental model (contract, boundaries, false-positive/TDD check, invariants)

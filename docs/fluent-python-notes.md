# Fluent Python (2nd Ed.) — Study Notes & Mental Models

A living reference of the rules Python follows, built chapter by chapter alongside the document chunker project.

## Roadmap
- [x] **Ch 1** — The Python Data Model
- [ ] **Ch 2** — An Array of Sequences *(next)*
- [ ] **Ch 3** — Dictionaries and Sets
- [ ] **Ch 17** — Iterators, Generators, and Classic Coroutines
- [ ] **Ch 7** — Functions as First-Class Objects
- [ ] **Ch 9** — Decorators and Closures
- [ ] **Ch 18** — `with`, `match`, and `else` Blocks

---

## Chapter 1: The Python Data Model

### Mental Model
> **Python syntax and built-in functions are dispatchers to dunder (special) methods — with predictable fallback chains.**

Think of Python as a **framework**, and dunder methods (`__len__`, `__getitem__`, `__repr__`, `__eq__`, `__bool__`) as the **hooks** your classes plug into.

- **One unified protocol for built-ins and custom classes:** Built-in types (`list`, `str`, `tuple`) do not have exclusive access to `len()`, `[]`, `for`, `in`, `sorted()`, or `reversed()`. When your custom class implements the same dunder hooks, it plugs seamlessly into Python's syntax and the entire standard library (and into tools like `pytest`, which calls `repr()` to render readable assertion diffs).
- **Predictability comes from fallback chains:** Even when you don't implement a dunder method (like `__iter__`, `__contains__`, `__bool__`, or `__str__`), Python doesn't immediately fail — it walks a fixed fallback chain (see table below). Knowing those chains lets you predict exactly what any Python object will do without guessing.
- **Why this pays off for new libraries:** Libraries like NumPy, Pandas, PyTorch, and LangChain aren't using "magic" — they are simply implementing these same Data Model hooks (`__getitem__` for slicing tensors/DataFrames, `__iter__` for streaming batches, `__repr__` for inspection). Once you know the Data Model, every Pythonic library becomes immediately readable.

### Core Rules
1. **Speak Python's protocols instead of inventing custom method names.**
   Prefer `len(doc)`, `doc[i]`, `for c in doc` over `doc.get_chunk_count()`, `doc.get_chunk_at(i)`.
2. **Dunders are for the interpreter to call, not for you.**
   You *define* `__len__`, `__getitem__`, `__repr__`, `__eq__`; you *call* `len(x)`, `x[i]`, `repr(x)`, `a == b`.
3. **Type annotations are ignored at runtime.**
   Return-type hints like `-> str | list[str]` are checked statically by `mypy`, not enforced by Python when the code runs. Runtime types come strictly from what your code actually returns.

### Key Concepts
- **Sequence:** An ordered collection indexed by integer positions (`0, 1, 2, ...`) implementing `__len__` and `__getitem__`. Examples: `list`, `tuple`, `str`, `range` (unlike `dict`/`set`).
- **`slice`:** Writing `obj[0:2]` or `obj[1:5:2]` constructs a `slice(start, stop, step)` object and calls `obj.__getitem__(slice(...))`.
- **`__repr__` vs `__str__`:**
  - `__repr__`: Developer-facing (REPL, debugger, containers like `[obj]`, `pytest` failure diffs). Should be unambiguous.
  - `__str__`: End-user-facing (`print()`, `str()`).
  - Always implement `__repr__` first; only add `__str__` when you need a different user-facing format.

### Fallback Chains (How to Predict Python)
| Expression | Primary hook | Fallback 1 | Fallback 2 |
|---|---|---|---|
| `for x in obj:` | `obj.__iter__()` | `obj.__getitem__(0, 1, ...)` until `IndexError` | `TypeError` |
| `x in obj` | `obj.__contains__(x)` | Iterate (`__iter__` or `__getitem__`) + `==` scan | `TypeError` |
| `bool(obj)` / `if obj:` | `obj.__bool__()` | `obj.__len__() != 0` | `True` |
| `str(obj)` / `print(obj)` | `obj.__str__()` | `obj.__repr__()` | `object.__repr__` (`<Cls at 0x...>`) |
| `a == b` | `a.__eq__(b)` | If `NotImplemented`: `b.__eq__(a)` | `a is b` (`object.__eq__`) |

### Gotchas to Remember
- **Default `==` is identity, not value:** Every class inherits `object.__eq__`, which checks `self is other`. Two distinct instances with identical data compare `False` until you implement `__eq__`.
- **Return `NotImplemented` in `__eq__` for unknown types** (after checking `isinstance(other, ...)`), not `False` — returning `False` short-circuits and prevents Python from trying `other.__eq__(self)`. Note that `NotImplemented` is a *special return value*, not an exception: comparing incompatible types evaluates to `False`, never raises.
- **Prefer `@dataclass(frozen=True)` for value objects (like `Chunk`):** Auto-generates `__init__`, `__repr__`, `__eq__`, and `__hash__` from type annotations so fields never get out of sync when you add new ones. Immutability keeps data pipelines safe (produce updated copies with `dataclasses.replace(...)` rather than mutating in place) and makes instances hashable for `set`/`dict`.
- **Avoid aliasing in `__init__`:** Storing a mutable argument directly (`self._items = items`) lets callers mutate your object from the outside. Make a defensive copy (`tuple(items)` or `list(items)`).
- **Use `!r` in `__repr__` for string fields:** `f"Document(source={self.source!r})"` preserves quotes and escapes special characters so debug output is unambiguous.
- **Type `int | slice` in `__getitem__` with `@overload`:** Without `@overload`, `mypy` only sees `Chunk | list[Chunk]` and rejects `doc[0].text`. Declare `@overload` stubs (`int -> Chunk`, `slice -> list[Chunk]`) above the real implementation so `mypy` narrows the return type by argument type.

---

## Testing Mental Model (4 Questions for Any Class or Function)

When designing tests, don't just copy a checklist — walk through these 4 questions to systematically find what actually needs protection:

### 1. Contract — *What promises does this object make?*
List every public behavior callers rely on, and write a focused test for each promise.
- **Example (a Python sequence):** `len(x)`, indexing (`x[0]`), slicing (`x[0:2]`), iteration (`for item in x`), membership (`item in x`), `reversed(x)`, truthiness (`bool(x)`), `repr(x)`, and value equality (`a == b`, `a != c`).
- **Why:** If you later refactor the internal storage (e.g. changing `list` to `tuple` or adding a cache), your contract tests prove you didn't break callers.

### 2. Boundaries & Edges — *Where are the corners where bugs hide?*
Happy-path tests rarely catch real bugs; bugs live at the edges. Always test:
- **Empty & minimal inputs:** `[]`, `""`, single-element collections (`bool(empty) is False`, `len(empty) == 0`).
- **Index extremes:** first item (`[0]`), last item (`[-1]`), empty slice (`[0:0]`), out-of-bounds access (`with pytest.raises(IndexError):`).
- **Incompatible types:** comparing to another type (`doc != "not a doc"` should return `False`, not raise an exception).

### 3. False-Positive Check (TDD "Red" Principle) — *Could this test pass by accident?*
After writing a test, ask: **"If the code I'm trying to test were deleted or broken, would this test actually fail?"**
- **Real example we hit:** Testing `Document([chunk1], "s") == Document([chunk1], "s")` by reusing the *same* `chunk1` object passed **even when `Chunk` had no `__eq__`** — because `chunk1 is chunk1` is always `True`!
- **Fix:** Construct **separate** `Chunk(...)` instances with identical values so the test actually proves value equality rather than accidental memory-address equality.
- **TDD connection:** This is why TDD starts with a failing test (the "Red" step): watching the test fail first proves it truly guards against the bug.

### 4. Invariants — *What rules must NEVER break, no matter what the caller does?*
An invariant is an internal guarantee that must hold across the object's entire lifetime. To test an invariant, **try to break it on purpose**:
- **Example (aliasing invariant):** *"Mutating the list passed into `Document(chunks, source)` must never change the `Document`."*
  ```python
  chunks = [Chunk("a", 0, "s.txt")]
  doc = Document(chunks, "s.txt")
  chunks.append(Chunk("b", 1, "s.txt"))  # try to corrupt doc from outside
  assert len(doc) == 1                    # invariant held!
  ```
- **Example (immutability invariant):** *"A frozen `Chunk` must reject attribute mutation"* (`with pytest.raises(FrozenInstanceError): chunk.text = "changed"`).

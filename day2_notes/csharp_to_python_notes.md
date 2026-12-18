# Day 2 — Mapping C# concepts to Python

Quick-reference notes while watching the course (functions, classes, OOP, modules, packages, pip, errors).

## Functions

| C# | Python |
|---|---|
| `int Add(int a, int b) { return a + b; }` | `def add(a: int, b: int) -> int: return a + b` |
| Method overloading (same name, different params) | Not supported directly — use default args or `*args` |
| `void` return | returning `None` (or omitting `return`) |
| Optional params: `void F(int x, int y = 5)` | `def f(x, y=5): ...` |
| `params int[] nums` | `def f(*nums): ...` |

## Classes / OOP

| C# | Python |
|---|---|
| `public class Ticket { }` | `class Ticket: ...` |
| Constructor: `public Ticket(string title)` | `def __init__(self, title): ...` |
| `this.title = title;` | `self.title = title` |
| `public`/`private` fields | No real enforcement — `_name` = "internal", `__name` = name-mangled |
| `override` + `virtual` | just redefine the method in the subclass (no keyword needed) |
| Interfaces (`IComparable`) | "duck typing" / `Protocol` (typing module) / ABCs (`abc.ABC`) |
| `ToString()` | `__repr__` / `__str__` |
| `IEnumerable<T>` / `yield return` | iterators / generators / `yield` |
| Properties (`get; set;`) | `@property` / `@x.setter` decorators |
| Static members (`static int Count`) | class-level attribute, or `@staticmethod` / `@classmethod` |

```python
class Ticket:
    total_count = 0  # like a C# static field

    def __init__(self, title: str):
        self.title = title
        Ticket.total_count += 1

    def __repr__(self) -> str:
        return f"Ticket({self.title!r})"
```

## Modules / Packages

| C# | Python |
|---|---|
| `namespace` | a `.py` file, or a package (folder with `__init__.py`) |
| `using System.Linq;` | `import os` / `from pathlib import Path` |
| NuGet package manager | `pip` (installs from PyPI) |
| `.csproj` dependency list | `requirements.txt` (or `pyproject.toml`) |
| `dotnet add package X` | `pip install X` |
| Assembly (`.dll`) | no real equivalent — Python ships source, or a wheel (`.whl`) |

```bash
# Create and use a virtual environment (like a project-local NuGet cache)
python3 -m venv .venv
source .venv/bin/activate
pip install requests
pip freeze > requirements.txt
```

## Errors / Exceptions

| C# | Python |
|---|---|
| `try { } catch (Exception e) { }` | `try: ... except Exception as e: ...` |
| `finally { }` | `finally:` (same meaning) |
| `throw new ArgumentException("bad")` | `raise ValueError("bad")` |
| Custom exception: `class MyError : Exception` | `class MyError(Exception): pass` |
| `catch` order matters (most specific first) | same rule applies in Python |
| No `else` on try in C# | Python's `try/except/else` — `else` runs only if no exception was raised |

```python
try:
    value = int(user_input)
except ValueError as e:
    print(f"not a number: {e}")
else:
    print(f"got a valid number: {value}")
finally:
    print("done validating")
```

## Biggest mental shifts coming from C#

1. **No compiler, no static types by default.** Type hints (`def f(x: int) -> int`) are optional documentation — nothing enforces them at runtime unless you add a tool like `mypy` or `pydantic`.
2. **Indentation is syntax**, not just style — a wrong indent is a `SyntaxError` or silently changes which block a line belongs to.
3. **Everything is an object**, including functions — you can pass a function around like a value (`callback = my_function`).
4. **Duck typing over interfaces** — "if it has a `.read()` method, it's readable", no need to formally implement an interface.
5. **`pip`/venv instead of NuGet/`.csproj`** — dependencies are a flat `requirements.txt`, not an XML project file.

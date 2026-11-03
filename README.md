# Learn Python 🐍

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/Python-3.12%20to%203.15-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![CI](https://github.com/TheLearningHubOrg/learn-python/actions/workflows/ci.yml/badge.svg)](https://github.com/TheLearningHubOrg/learn-python/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/TheLearningHubOrg/learn-python)](https://github.com/TheLearningHubOrg/learn-python/releases)
[![Free-threaded CPython](https://img.shields.io/badge/CPython-free--threaded%20PEP%20779-purple.svg)](https://peps.python.org/pep-0779/)
[![Starter: FastAPI](https://img.shields.io/badge/starter-FastAPI%20%2B%20pytest-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

**From your first Python script to staff-level knowledge of how CPython runs it.**  
Syntax and core types, functions and data structures, classes and the object model, memory and the garbage collector, asyncio and the GIL, testing, profiling and deployment, then bytecode and allocator internals.

[Getting Started](#1-stage-1-toolchain-syntax--core-types) • [Functions & Data](#2-stage-2-functions-data-structures--modules) • [Objects & Memory](#3-stage-3-classes-object-model-memory--errors) • [Concurrency](#4-stage-4-concurrency-asyncio--the-gil) • [I/O & Testing](#5-stage-5-io-http-validation--testing) • [Performance & Deployment](#6-stage-6-performance-profiling--deployment) • [Interview Prep](#7-stage-7-staff-python-engineer-interview-handbook--cheatsheet)

<br/>

<a href="https://www.buymeacoffee.com/manthanank">
  <img src="public/bmc-button.svg" alt="Buy Me A Coffee" width="180">
</a>

</div>

---

Every example in this guide is Python, because this is a guide to the Python language and its reference implementation, CPython. The starter project in [`app/`](app/) is a small bookshelf API written with the standard library plus FastAPI and Pydantic, the most common way Python services are written today, and its tests use pytest, the de facto Python test runner. Shell snippets appear only for commands you type in a terminal.

## 🗺️ 7-Stage Pedagogical Roadmap

```mermaid
flowchart LR
    S1["Stage 1: Toolchain & Core Types"] --> S2["Stage 2: Functions, Data & Modules"]
    S2 --> S3["Stage 3: Objects, Memory & Errors"]
    S3 --> S4["Stage 4: Concurrency & GIL"]
    S4 --> S5["Stage 5: I/O, HTTP & Testing"]
    S5 --> S6["Stage 6: Performance & Deployment"]
    S6 --> M["Masterclasses M1-M2"]
    M --> S7["Stage 7: Staff Interview Handbook"]
```

| Stage | Focus Domain | Core Concepts & Engineering Outcomes |
| :--- | :--- | :--- |
| **Stage 1** | **Toolchain, Syntax & Core Types** | Install Python 3.15 with `uv` or the python.org installer, create a `venv`, run scripts with `python -m`. Names vs objects, `int`/`float`/`Decimal`, `str`/`bytes`, f-strings and t-strings, truthiness, `if`/`for`/`while`/loop-`else`, `match`/`case`, basic type hints. Outcome: you can read and run the starter project and write its Stage 1 helpers yourself. |
| **Stage 2** | **Functions, Data Structures & Modules** | Positional-only `/` and keyword-only `*` parameters, `*args`/`**kwargs`, the mutable-default trap, LEGB scope, closures, decorators with `functools.wraps`. `list`/`tuple`/`dict`/`set` costs, comprehensions, iterators and generators, `collections`, `itertools`, `functools`, packages, `sys.path` and `lazy import`. Outcome: you can build `Catalog` from scratch. |
| **Stage 3** | **Classes, Object Model, Memory & Errors** | Classes, dunder methods, properties and descriptors, `super()` and C3 MRO, `@dataclass(frozen=True, slots=True)`, `StrEnum`, ABCs vs `Protocol`, PEP 695 generics and variance, metaclasses vs `__init_subclass__`, reference counting and the cycle collector, `__slots__` and `weakref`, exception hierarchies, chaining, `add_note`, `ExceptionGroup`, `with` and `ExitStack`. Outcome: you can model a domain the way `app/models.py` does and explain what happens in memory. |
| **Stage 4** | **Concurrency, Asyncio & the GIL** | The GIL and its 5 ms switch interval, free-threaded builds (PEP 703, supported since 3.14), `threading` vs `multiprocessing` vs `asyncio`, the event loop, `TaskGroup`, `except*`. |
| **Stage 5** | **I/O, HTTP, Validation & Testing** | `pathlib`, Pydantic v2 validation, ASGI servers and FastAPI, pytest fixtures and the FastAPI `TestClient`. |
| **Stage 6** | **Performance, Profiling & Deployment** | `tracemalloc`, `cProfile` and the new `profiling.sampling` sampler, multi-stage Docker images, the CPython internals lab in `src/`. |
| **Masterclasses** | **CPython compiler & adaptive interpreter, pymalloc** | Source to AST to bytecode, `_PyInterpreterFrame`, PEP 659 specialisation read with `dis.dis(adaptive=True)`, arenas, pools and blocks. |
| **Stage 7** | **Staff Interview Handbook** | Interview Q&As grouped by core concepts, internals, design and debugging scenarios, plus a one-page cheatsheet. |

---

## 🆕 Python Versions, What's New & Migration

Python ships one feature release every October (PEP 602). Each release gets two years of bug fixes, then security fixes only, for five years in total. This guide targets **Python 3.15**, the current stable release, and the starter project runs on 3.12 and later because it uses PEP 695 generic syntax and `itertools.batched`.

### V.1 Release Timeline

```mermaid
timeline
    title CPython releases that matter for this guide
    section 3.11 (Oct 2022)
      Specialising adaptive interpreter : PEP 659, often 10-60% faster
      Exception groups and except* : PEP 654, asyncio.TaskGroup
    section 3.12 (Oct 2023)
      Type parameter syntax : PEP 695, class Box[T]
      f-strings in the grammar : PEP 701, any quotes inside
      Inlined comprehensions : PEP 709
    section 3.13 (Oct 2024)
      Free-threaded build, experimental : PEP 703, python3.13t
      New interactive REPL : colour, multiline editing
      Dead batteries removed : PEP 594
    section 3.14 (Oct 2025)
      Deferred annotations : PEP 649 and 749, annotationlib
      Template strings : PEP 750, t-prefixed literals
      Free threading supported : PEP 779
    section 3.15 (Oct 2026, current stable)
      Explicit lazy imports : PEP 810, lazy import json
      frozendict built-in : PEP 814
      UTF-8 by default : PEP 686
```

### V.2 Compatibility Matrix

Dates and status come from the python.org release table as of November 2026.

| Python | First released | Status | End of support | Free-threaded build | Notes for this guide |
| --- | --- | --- | --- | --- | --- |
| 3.15 | 2026-10-09 | Bug fixes (current stable) | 2031-10 | Supported, optional (`python3.15t`) | Target version. Lazy imports, `frozendict`, UTF-8 default. |
| 3.14 | 2025-10-07 | Bug fixes | 2030-10 | Supported, optional (`python3.14t`) | Docker image in this repo uses `python:3.14-slim`. |
| 3.13 | 2024-10-07 | Security fixes only | 2029-10 | Experimental | New REPL, experimental JIT. |
| 3.12 | 2023-10-02 | Security fixes only | 2028-10 | No | Oldest version the starter supports. |
| 3.11 | 2022-10-24 | Security fixes only | 2027-10 | No | First release with the adaptive interpreter. |
| 3.10 and older | 2021-10-04 | End of life since 2026-10 | Ended | No | Upgrade. No more security fixes. |

| Starter dependency | Pinned version | Why it is here |
| --- | --- | --- |
| FastAPI | 0.162.0 | HTTP layer of the bookshelf API |
| Pydantic | 2.14.2 | Request validation (Rust core) |
| uvicorn | 0.54.0 | Production ASGI server |
| pytest | 9.2.0 | Test runner |
| ruff | 0.17.3 | Linter and import sorter |

### V.3 What's New in Python 3.15

#### Explicit lazy imports (PEP 810)

A module-level `lazy import` binds the name immediately but loads the module the first time the name is used. CLI tools and large services start faster because rarely used dependencies are never imported on most runs.

```python
# Before: every run pays for json and the whole http.client import chain.
import json
from http.client import HTTPSConnection

# After (3.15+): nothing loads until the name is touched.
lazy import json
lazy from http.client import HTTPSConnection

def main(argv: list[str]) -> None:
    if "--json" in argv:
        print(json.dumps({"ok": True}))   # json is imported here, once
```

`lazy` is a soft keyword, allowed only at module scope. `lazy from m import *` is a `SyntaxError`. Import errors surface at first use, not at the `import` line, so keep lazy imports for optional or heavy dependencies.

#### `frozendict` built-in (PEP 814)

An immutable, hashable mapping. It is not a subclass of `dict`, so `isinstance(fd, dict)` is `False`.

```python
# Before: MappingProxyType is read-only but not hashable, and the
# underlying dict can still change behind the proxy.
from types import MappingProxyType
defaults = MappingProxyType({"page_size": 20})

# After (3.15+): a real immutable value that can be a dict key or set member.
defaults = frozendict(page_size=20)
cache = {defaults: "rendered page"}
```

#### UTF-8 is the default text encoding (PEP 686)

`open()`, `Path.read_text()` and friends now use UTF-8 when you pass no `encoding`, on every platform. Before 3.15, Windows used the ANSI code page (often cp1252), so the same script could read a file correctly on Linux and garble it on Windows.

```python
from pathlib import Path

# Before: portable code had to say encoding="utf-8" every time.
text = Path("books.csv").read_text(encoding="utf-8")

# After (3.15+): UTF-8 unless you opt out with PYTHONUTF8=0 or -X utf8=0.
text = Path("books.csv").read_text()
```

Keep writing `encoding="utf-8"` in libraries that still support 3.14 and older.

#### Unpacking in comprehensions (PEP 798)

```python
shelves = [["Fluent Python"], ["Effective Java", "SICP"]]

# Before
titles = [title for shelf in shelves for title in shelf]

# After (3.15+)
titles = [*shelf for shelf in shelves]
merged = {**d for d in ({"a": 1}, {"b": 2})}
```

#### The `profiling` package and a sampling profiler (PEP 799)

The deterministic profiler is now `profiling.tracing`, and `profiling.sampling` adds a low-overhead statistical profiler that can attach to a running process.

```bash
# Before: deterministic, slows the program, cannot attach to a live process
python -m cProfile -s tottime app.py

# After (3.15+): sample a script or a running PID and write a flame graph
python -m profiling.sampling run --flamegraph -o profile.html app.py
python -m profiling.sampling attach --flamegraph -d 30 -o live.html 12345
```

#### Carried forward from 3.14

| Feature | Before | After |
| --- | --- | --- |
| Deferred annotations (PEP 649/749) | `from __future__ import annotations` to allow forward references | Annotations are evaluated lazily by default; read them with `annotationlib.get_annotations(obj, format=Format.STRING)` |
| Template strings (PEP 750) | `f"<p>{name}</p>"` gives a finished `str`, too late to escape `name` | `t"<p>{name}</p>"` gives a `string.templatelib.Template` whose `.interpolations` a renderer can escape |
| `except` without brackets (PEP 758) | `except (TimeoutError, ConnectionError):` | `except TimeoutError, ConnectionError:` (only when there is no `as`) |
| Flow control in `finally` (PEP 765) | `return` inside `finally` silently swallowed exceptions | Now a `SyntaxWarning` |
| Multiple interpreters (PEP 734) | C API only | `concurrent.interpreters` and `InterpreterPoolExecutor` |
| Zstandard (PEP 784) | third-party `zstandard` package | `from compression import zstd` |

### V.4 Migration Guide (3.12 / 3.13 → 3.15)

```bash
# 1. Install the new interpreter next to the old one
uv python install 3.15                 # or the python.org installer / your distro package

# 2. Recreate the virtual environment; never upgrade a venv in place
rm -rf .venv
uv venv --python 3.15
uv pip install -r requirements.txt -r requirements-dev.txt

# 3. Turn deprecation warnings into errors and run the tests
python -W error::DeprecationWarning -m pytest -q

# 4. Let ruff rewrite old idioms for the new minimum version
ruff check --select UP --target-version py315 --fix .

# 5. Add the new version to CI before you drop the old one
#    (.github/workflows/ci.yml -> matrix.python)
```

Things to check by hand:

1. Files read without `encoding=` now decode as UTF-8 on Windows. Search for `open(` and `read_text(` and decide per call.
2. Code that inspected `__annotations__` directly may now see annotate functions instead of a filled-in dict. Use `annotationlib.get_annotations()`.
3. `return`, `break` or `continue` inside `finally` produce a `SyntaxWarning` since 3.14. Move them out.
4. C extensions must be rebuilt for each feature release. Check that every dependency publishes wheels for 3.15 (and for `3.15t` if you use the free-threaded build).

### V.5 Deprecations & Breaking Changes

| Version | Deprecated / removed | Replacement | What breaks and how to fix it |
| --- | --- | --- | --- |
| 3.15 | `__cached__` module attribute no longer set | `module.__spec__.cached` | Tools that located `.pyc` files through `__cached__` get `AttributeError`. |
| 3.15 | `profile` module deprecated (removal planned for 3.17) | `profiling.tracing` or `cProfile` | Pure-Python profiler scripts keep working for now; switch before 3.17. |
| 3.15 | `import` lines in `.pth` files (PEP 829) | `.start` files with `pkg.mod:callable` entry points | Packages that run code at startup through `.pth` files need a `.start` file. |
| 3.15 | `re.match()` soft-deprecated | `re.prefixmatch()` | Nothing breaks; new code should use the clearer name. |
| 3.14 | `int()` no longer falls back to `__trunc__()` | Implement `__int__()` or `__index__()` | `int(obj)` raises `TypeError` for classes that only defined `__trunc__`. |
| 3.14 | `NotImplemented` in a boolean context | Return `NotImplemented` only from binary dunders | `if NotImplemented:` raises `TypeError`. |
| 3.14 | `multiprocessing` default start method on Linux is `forkserver` | Pass `mp_context` explicitly if you depend on `fork` | Code that relied on inherited globals after `fork` sees fresh module state. |
| 3.13 | 19 "dead battery" modules removed (PEP 594): `cgi`, `crypt`, `telnetlib`, `imghdr`, `pipes` and more | `email.message`, `hashlib`, `subprocess`, third-party packages | `ModuleNotFoundError` at import. |
| 3.12 | `distutils` removed (PEP 632) | `setuptools`, `sysconfig` | Old `setup.py` files that import `distutils` fail. |

---

## 📋 Table of Contents

- [🆕 Python Versions, What's New & Migration](#-python-versions-whats-new--migration)
- [1. Stage 1: Toolchain, Syntax & Core Types](#1-stage-1-toolchain-syntax--core-types)
  - [1.1 What Python Is: Language, Implementations and Design Philosophy](#11-what-python-is-language-implementations-and-design-philosophy)
  - [1.2 Installing Python and Managing Environments](#12-installing-python-and-managing-environments)
  - [1.3 Running the Starter Project: Line-by-Line](#13-running-the-starter-project-line-by-line)
  - [1.4 The REPL, Scripts, Modules and `__main__`](#14-the-repl-scripts-modules-and-__main__)
  - [1.5 Names, Objects and Dynamic Strong Typing](#15-names-objects-and-dynamic-strong-typing)
  - [1.6 Numbers: `int`, `float`, `Decimal` and `Fraction`](#16-numbers-int-float-decimal-and-fraction)
  - [1.7 Strings, Bytes and Formatting](#17-strings-bytes-and-formatting)
  - [1.8 Booleans, Truthiness and Comparisons](#18-booleans-truthiness-and-comparisons)
  - [1.9 Control Flow: `if`, Loops, Loop `else` and `match`](#19-control-flow-if-loops-loop-else-and-match)
  - [1.10 Type Hints: The Basics](#110-type-hints-the-basics)
  - [1.11 Pitfalls](#111-pitfalls)
  - [1.12 Best Practices](#112-best-practices)
  - [1.13 Hands-on Exercise](#113-hands-on-exercise)
- [2. Stage 2: Functions, Data Structures & Modules](#2-stage-2-functions-data-structures--modules)
  - [2.1 Defining and Calling Functions](#21-defining-and-calling-functions)
  - [2.2 Default Values and the Mutable Default Trap](#22-default-values-and-the-mutable-default-trap)
  - [2.3 Scope, LEGB and Closures](#23-scope-legb-and-closures)
  - [2.4 First-Class Functions, Lambdas and Decorators](#24-first-class-functions-lambdas-and-decorators)
  - [2.5 Lists and Tuples](#25-lists-and-tuples)
  - [2.6 Dicts and Sets](#26-dicts-and-sets)
  - [2.7 Comprehensions and Generator Expressions](#27-comprehensions-and-generator-expressions)
  - [2.8 Iterators and Generators](#28-iterators-and-generators)
  - [2.9 The `collections` Module](#29-the-collections-module)
  - [2.10 `itertools` and `functools`](#210-itertools-and-functools)
  - [2.11 Modules, Packages and Imports](#211-modules-packages-and-imports)
  - [2.12 Pitfalls](#212-pitfalls)
  - [2.13 Best Practices](#213-best-practices)
  - [2.14 Hands-on Exercise](#214-hands-on-exercise)
- [3. Stage 3: Classes, Object Model, Memory & Errors](#3-stage-3-classes-object-model-memory--errors)
  - [3.1 Classes and Instances](#31-classes-and-instances)
  - [3.2 Dunder Methods and the Data Model](#32-dunder-methods-and-the-data-model)
  - [3.3 Attribute Lookup, Properties and the Descriptor Protocol](#33-attribute-lookup-properties-and-the-descriptor-protocol)
  - [3.4 Inheritance, `super()` and the MRO](#34-inheritance-super-and-the-mro)
  - [3.5 Dataclasses, Enums and Immutable Records](#35-dataclasses-enums-and-immutable-records)
  - [3.6 Abstract Base Classes, Protocols and Generics](#36-abstract-base-classes-protocols-and-generics)
  - [3.7 Class Creation: Metaclasses and `__init_subclass__`](#37-class-creation-metaclasses-and-__init_subclass__)
  - [3.8 The Memory Model: References, Reference Counting and the Cycle Collector](#38-the-memory-model-references-reference-counting-and-the-cycle-collector)
  - [3.9 Exceptions: Hierarchies, Chaining, Notes and Groups](#39-exceptions-hierarchies-chaining-notes-and-groups)
  - [3.10 Context Managers and Resource Cleanup](#310-context-managers-and-resource-cleanup)
  - [3.11 Pitfalls](#311-pitfalls)
  - [3.12 Best Practices](#312-best-practices)
  - [3.13 Hands-on Exercise](#313-hands-on-exercise)
- [4. Stage 4: Concurrency, Asyncio & the GIL](#4-stage-4-concurrency-asyncio--the-gil)
  - [4.1 The Global Interpreter Lock (GIL)](#41-the-global-interpreter-lock-gil)
  - [4.2 Free-Threaded CPython (PEP 703, PEP 779)](#42-free-threaded-cpython-pep-703-pep-779)
  - [4.3 Concurrency Matrix: Threading vs Multiprocessing vs Asyncio](#43-concurrency-matrix-threading-vs-multiprocessing-vs-asyncio)
  - [4.4 Asyncio Architecture: Event Loop, Coroutines and TaskGroups](#44-asyncio-architecture-event-loop-coroutines-and-taskgroups)
  - [4.5 Exception Groups in Concurrent Code](#45-exception-groups-in-concurrent-code)
- [5. Stage 5: I/O, HTTP, Validation & Testing](#5-stage-5-io-http-validation--testing)
  - [5.1 Files and Paths with `pathlib`](#51-files-and-paths-with-pathlib)
  - [5.2 Runtime Validation with Pydantic v2](#52-runtime-validation-with-pydantic-v2)
  - [5.3 High-Throughput ASGI Architectures](#53-high-throughput-asgi-architectures)
  - [5.4 Testing with pytest](#54-testing-with-pytest)
- [6. Stage 6: Performance, Profiling & Deployment](#6-stage-6-performance-profiling--deployment)
  - [6.1 Profiling, Memory Leaks and Observability](#61-profiling-memory-leaks-and-observability)
  - [6.2 Docker Containerization](#62-docker-containerization)
  - [6.3 The CPython Internals Lab (`src/`)](#63-the-cpython-internals-lab-src)
- [M1. Masterclass: CPython Compiler, Bytecode & the Adaptive Interpreter](#m1-masterclass-cpython-compiler-bytecode--the-adaptive-interpreter)
  - [M1.1 The Compilation Pipeline](#m11-the-compilation-pipeline)
  - [M1.2 Frames and the Evaluation Loop](#m12-frames-and-the-evaluation-loop)
  - [M1.3 PEP 659: The Specialising Adaptive Interpreter](#m13-pep-659-the-specialising-adaptive-interpreter)
  - [M1.4 Reading Bytecode with `dis`](#m14-reading-bytecode-with-dis)
- [M2. Masterclass: CPython Memory Allocator (pymalloc)](#m2-masterclass-cpython-memory-allocator-pymalloc)
  - [M2.1 Arenas, Pools and Blocks](#m21-arenas-pools-and-blocks)
- [7. Stage 7: Staff Python Engineer Interview Handbook & Cheatsheet](#7-stage-7-staff-python-engineer-interview-handbook--cheatsheet)
  - [7.1 Core Concepts (Q1-Q11)](#71-core-concepts-q1-q11)
  - [7.2 Internals & Performance (Q12-Q24)](#72-internals--performance-q12-q24)
  - [7.3 Architecture & Design (Q25-Q33)](#73-architecture--design-q25-q33)
  - [7.4 Scenario & Debugging Questions (Q34-Q40)](#74-scenario--debugging-questions-q34-q40)
  - [7.5 Staff Cheatsheet](#75-staff-cheatsheet)
- [🧪 Example Projects](#-example-projects)
- [📝 Cheat Sheets](#-cheat-sheets)
- [📚 Resources](#-resources)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [🙏 Acknowledgments](#-acknowledgments)
- [🌐 Connect with me](#-connect-with-me)
- [☕ Support](#-support)

---

## 1. Stage 1: Toolchain, Syntax & Core Types

This stage takes you from an empty machine to a running Python program and the core types every later stage builds on. You need a terminal and a text editor; no prior Python is assumed, though some programming experience helps. At the end you can install Python, isolate a project in a virtual environment, run the starter project and its tests, and write the string, number and control-flow helpers in [`app/text.py`](app/text.py) yourself.

```mermaid
flowchart LR
    SRC["books.py (source text)"] --> PY["python interpreter"]
    PY --> COMP["compile to bytecode"]
    COMP --> PYC["__pycache__/*.pyc (imported modules only)"]
    COMP --> VM["evaluation loop runs bytecode"]
    VM --> OUT["output, files, network"]
    VENV[".venv/site-packages"] -.->|import| VM
    STD["standard library"] -.->|import| VM
```

### 1.1 What Python Is: Language, Implementations and Design Philosophy

Python is a general-purpose language created by Guido van Rossum, first released in 1991, and now steered by an elected Steering Council through the PEP (Python Enhancement Proposal) process. The **language** is defined by the Python Language Reference; an **implementation** is a program that runs it. When people say "Python" they almost always mean **CPython**, the reference implementation written in C, which is what python.org ships and what this guide describes.

```text
+-------------------+---------------------------------------------------------------+
| Execution model   | Compiled to bytecode, then run by a virtual machine (CPython) |
| Type discipline   | Strong: 1 + "2" raises TypeError, nothing is coerced silently |
| Type binding      | Dynamic: names have no type, the objects they point to do     |
| Paradigms         | Procedural, object-oriented, functional, metaprogramming      |
| Memory            | Automatic: reference counting plus a cycle-detecting GC       |
| Philosophy        | "Batteries included" standard library, Zen of Python (PEP 20) |
+-------------------+---------------------------------------------------------------+
```

| Implementation | Written in | Runs | When you would pick it |
| --- | --- | --- | --- |
| CPython | C | Bytecode interpreter, optional experimental JIT | The default. Every C extension (NumPy, pydantic-core) targets it first. |
| PyPy | RPython | Tracing JIT compiler | Long-running pure-Python CPU work; C extensions are slower or unsupported. |
| MicroPython | C | Tiny interpreter for microcontrollers | ESP32, RP2040 and other boards with kilobytes of RAM. |
| GraalPy | Java | On the GraalVM, with JIT | Embedding Python inside JVM applications. |
| Pyodide | CPython compiled to WebAssembly | In the browser | Notebooks and tools that run client-side. |

**Multi-paradigm in practice.** Everything is an object, including integers, functions, modules and classes (`isinstance(int, object)` is `True`), so you can pass functions around and attach attributes to them. You can write straight-line scripts, classes with inheritance, or pipelines of generators and higher-order functions, and mix them in one file. Metaprogramming hooks (decorators, descriptors, `__init_subclass__`, metaclasses) let libraries such as dataclasses, Pydantic and SQLAlchemy change how classes behave.

**The Zen of Python.** Run `python -c "import this"` to print PEP 20. The lines that shape everyday code review are: explicit is better than implicit, simple is better than complex, readability counts, errors should never pass silently, and there should be one obvious way to do it. When two designs both work, Python culture prefers the one a new team member can read without a comment.

### 1.2 Installing Python and Managing Environments

Never build projects on the interpreter your operating system uses for its own tools (`/usr/bin/python3` on Linux, the Xcode Python on macOS). Install your own, then give every project a **virtual environment**: a directory with its own `site-packages`, so two projects can depend on different versions of the same library.

```mermaid
flowchart TD
    BASE["Base interpreter: Python 3.15"] --> V1["projectA/.venv"]
    BASE --> V2["projectB/.venv"]
    V1 --> P1["fastapi 0.162, pydantic 2.14"]
    V2 --> P2["django 5.x, pydantic 1.x"]
    SYS["OS Python (leave alone)"]
```

**Option A: uv (fast, one tool for interpreters, venvs and packages).**

```bash
# install uv once (see docs.astral.sh/uv for Windows/PowerShell and Homebrew)
curl -LsSf https://astral.sh/uv/install.sh | sh

uv python install 3.15          # download a managed CPython build
uv venv --python 3.15           # create .venv in the current directory
uv pip install -r requirements.txt -r requirements-dev.txt
uv run pytest -q                # run inside the venv without activating it
```

**Option B: only what ships with Python.**

```bash
# macOS / Linux
python3.15 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-dev.txt
```

```powershell
# Windows: the py launcher picks the version
py -3.15 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt -r requirements-dev.txt
```

| Command | Role | What happens at runtime |
| :--- | :--- | :--- |
| `python -m venv .venv` | Create an environment | Copies or symlinks the interpreter into `.venv/bin` (`Scripts` on Windows) and writes `pyvenv.cfg` pointing at the base install. |
| `source .venv/bin/activate` | Use it in this shell | Prepends `.venv/bin` to `PATH`; `python` and `pip` now resolve to the venv. Nothing else changes. |
| `python -m pip install ...` | Install packages | Running pip through `-m` guarantees it installs into the interpreter you just named, not whichever `pip` is first on `PATH`. |
| `deactivate` | Leave | Restores the old `PATH`. |

| Tool | Manages interpreters | Lockfile | Speed | Typical use |
| --- | --- | --- | --- | --- |
| `venv` + `pip` | No | `requirements.txt` with `==` pins | Baseline | Always available, CI images, this repo |
| uv | Yes | `uv.lock` | Much faster (Rust resolver, global cache) | New projects, monorepos |
| Poetry | No | `poetry.lock` | Moderate | Library publishing with a single `pyproject.toml` |
| conda / mamba | Yes, plus non-Python libraries | `environment.yml` | Moderate | Data science stacks that need CUDA, MKL or GDAL binaries |

This repo pins exact versions in `requirements.txt` (runtime) and `requirements-dev.txt` (tests and lint) so CI and the Docker image install the same set.

### 1.3 Running the Starter Project: Line-by-Line

```text
learn-python/
├── app/                    # the starter project (Stages 1-3)
│   ├── __init__.py         # package marker, __version__
│   ├── __main__.py         # `python -m app` starts the server
│   ├── text.py             # Stage 1: strings, numbers, match/case
│   ├── catalog.py          # Stage 2: functions, collections, generators
│   ├── models.py           # Stage 3: dataclasses and enums
│   ├── errors.py           # Stage 3: exception hierarchy
│   ├── repository.py       # Stage 3: Protocol and PEP 695 generics
│   └── main.py             # FastAPI routes in front of the catalog
├── src/                    # the CPython internals lab (Stage 6, masterclasses)
├── tests/                  # pytest suites, one file per stage
├── requirements.txt        # pinned runtime dependencies
└── requirements-dev.txt    # pinned test and lint tools
```

```bash
git clone https://github.com/TheLearningHubOrg/learn-python.git
cd learn-python
python -m venv .venv && source .venv/bin/activate   # Windows: see 1.2
python -m pip install -r requirements.txt -r requirements-dev.txt

python -m pytest -q        # run every test
ruff check .               # lint
python -m app              # serve on http://localhost:8000
curl localhost:8000/health
curl "localhost:8000/books?tag=python"
```

The first function worth reading is ISBN validation, because it uses most of Stage 1 in twelve lines:

```python
def normalize_isbn(raw: str) -> str:
    digits = raw.replace("-", "").replace(" ", "").strip()
    if len(digits) != 13 or not digits.isdigit():
        raise InvalidIsbnError(raw, "an ISBN-13 has exactly 13 digits")
    # Weights alternate 1, 3, 1, 3 ... and the weighted sum must end in 0.
    total = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(digits))
    if total % 10 != 0:
        raise InvalidIsbnError(raw, "check digit does not match")
    return digits
```

| Line / API | Role | What happens at runtime |
| :--- | :--- | :--- |
| `def normalize_isbn(raw: str) -> str:` | Function with type hints | Creates a function object and binds it to the module-level name `normalize_isbn`. The hints are stored for tools; they are not checked. |
| `raw.replace("-", "")` | String method | Strings are immutable, so each call returns a **new** `str`. Chaining three calls creates three short-lived objects. |
| `len(digits) != 13 or not digits.isdigit()` | Guard | `or` short-circuits: if the length is wrong, `isdigit()` never runs. |
| `raise InvalidIsbnError(...)` | Fail fast | Builds the exception object and unwinds the stack until an `except` clause matches. |
| `enumerate(digits)` | Index plus value | Yields `(0, "9"), (1, "7"), ...` lazily; no list is built. |
| `3 if i % 2 else 1` | Conditional expression | `i % 2` is `0` (falsy) for even positions, so even positions weigh 1 and odd ones 3. |
| `sum(<generator>)` | Aggregate | The generator expression produces 13 products one at a time; `sum` consumes them without a temporary list. |
| `total % 10 != 0` | Checksum rule | `%` on `int` is exact; there is no float rounding anywhere in the function. |

Try it in the REPL:

```python
>>> from app.text import normalize_isbn
>>> normalize_isbn("978-0-306-40615-7")
'9780306406157'
>>> normalize_isbn("978-0-306-40615-8")
Traceback (most recent call last):
  ...
app.errors.InvalidIsbnError: invalid ISBN '978-0-306-40615-8': check digit does not match
```

### 1.4 The REPL, Scripts, Modules and `__main__`

Python code runs in one of four ways, and the differences matter for imports.

| How you run it | Example | `__name__` of the code | First entry of `sys.path` |
| --- | --- | --- | --- |
| Interactive REPL | `python` | `"__main__"` | `""` (the current directory) |
| One-liner | `python -c "print(2**64)"` | `"__main__"` | `""` |
| Script path | `python app/text.py` | `"__main__"` | the script's directory, `app/` |
| Module by name | `python -m app` | `"__main__"` for `app/__main__.py` | the current directory |

Running a file inside a package by path is the classic cause of `ModuleNotFoundError: No module named 'app'`: `sys.path[0]` becomes `app/`, so the parent directory that contains the `app` package is not searched. Use `python -m package.module` from the project root instead.

```python
# app/__main__.py
import os

import uvicorn


def main() -> None:
    port = int(os.environ.get("PORT", "8000"))
    # 0.0.0.0, not 127.0.0.1: inside a container, loopback is unreachable from the host.
    uvicorn.run("app.main:app", host="0.0.0.0", port=port, proxy_headers=True)


if __name__ == "__main__":
    main()
```

The `if __name__ == "__main__":` guard lets the same file be imported (by tests, by tools) without starting the server. Importing a module runs its top-level code exactly once; later imports return the cached module object from `sys.modules`.

The REPL in 3.13 and later has colour, multi-line editing, history search and paste mode (F3). Two helpers are worth learning on day one: `help(obj)` prints documentation, and `dir(obj)` lists attributes. `python -i script.py` runs a script and then drops you into a REPL with its variables still defined, which is the quickest way to poke at a failure.

### 1.5 Names, Objects and Dynamic Strong Typing

A Python variable is a **name bound to an object**, not a box that holds a value. Assignment never copies; it makes a name point at an object. Objects carry their type; names do not.

```mermaid
flowchart LR
    subgraph Names
      a["a"]
      b["b"]
      c["c"]
    end
    subgraph Heap["Objects on the heap"]
      L["list [1, 2, 3] (refcount 2)"]
      S["str 'hi' (refcount 1)"]
    end
    a --> L
    b --> L
    c --> S
```

```python
a = [1, 2, 3]
b = a            # no copy: a and b name the same list
b.append(4)
print(a)         # [1, 2, 3, 4]
print(a is b)    # True: same object
print(id(a) == id(b))  # True: is compares identity

x = 42           # x names an int
x = "forty-two"  # now x names a str; the int is freed if nothing else uses it
```

That is **dynamic typing**. Python is also **strongly typed**: operations check the types of their operands and refuse to guess.

```python
try:
    total = 10 + "20"
except TypeError as err:
    print(err)               # unsupported operand type(s) for +: 'int' and 'str'

total = 10 + int("20")       # 30: conversions are explicit
label = "count: " + str(10)  # "count: 10"
```

**Mutability decides what "change" means.** `+=` on a list mutates the object in place, so every name sees the change. `+=` on a string builds a new object and rebinds only the left-hand name.

```python
x = [1, 2]; y = x; y += [3]; print(x)   # [1, 2, 3]  list.__iadd__ mutates
s = "a";    t = s; t += "b"; print(s)   # a          str is immutable, t is rebound
```

| Type | Mutable | Hashable (dict key / set member) | Typical use |
| :--- | :--- | :--- | :--- |
| `int`, `float`, `complex`, `bool` | No | Yes | Numbers and flags |
| `str`, `bytes` | No | Yes | Text, binary data |
| `tuple` | No | Yes, if every item is hashable | Fixed records, multiple return values, dict keys |
| `frozenset`, `frozendict` (3.15) | No | Yes | Immutable sets and mappings |
| `list` | Yes | No | Ordered, growable sequences |
| `dict` | Yes | No | Key-value lookup, insertion-ordered |
| `set` | Yes | No | Membership tests, de-duplication |
| `bytearray` | Yes | No | Mutable binary buffers |

**`is` versus `==`.** `==` asks "equal value?" and calls `__eq__`. `is` asks "same object?" and cannot be overridden. Use `is` only for singletons: `None`, `True`, `False`, and sentinel objects you create. CPython caches small integers (-5 to 256) and some strings, so `a is b` can be `True` for equal small values by accident, which makes `is` with numbers or strings a latent bug.

### 1.6 Numbers: `int`, `float`, `Decimal` and `Fraction`

```python
2 ** 100          # 1267650600228229401496703205376  (int has no fixed size)
7 / 2             # 3.5   true division always returns float
7 // 2            # 3     floor division
-7 // 2           # -4    floors toward negative infinity, not toward zero
-7 % 3            # 2     result takes the sign of the divisor
divmod(-7, 2)     # (-4, 1)
1_000_000         # underscores are allowed in numeric literals
0xFF, 0o17, 0b1010
```

`float` is an IEEE 754 double: 53 bits of precision, about 15-17 significant decimal digits. Decimal fractions such as 0.1 have no exact binary form, so arithmetic drifts.

```python
0.1 + 0.2              # 0.30000000000000004
0.1 * 3 == 0.3         # False
import math
math.isclose(0.1 * 3, 0.3)   # True: compare floats with a tolerance
round(2.675, 2)        # 2.67: 2.675 is stored as 2.67499999...
round(0.5), round(1.5), round(2.5)   # (0, 2, 2): round-half-to-even
```

For money, use `decimal.Decimal`, and build it from a **string**: `Decimal(0.1)` faithfully copies the binary error, `Decimal("0.1")` does not. The starter does this in `parse_price`:

```python
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

CENT = Decimal("0.01")


def parse_price(raw: str | int | float | Decimal) -> Decimal:
    try:
        value = Decimal(str(raw)).quantize(CENT, rounding=ROUND_HALF_UP)
    except InvalidOperation as exc:
        raise ValueError(f"not a price: {raw!r}") from exc
    if value < 0:
        raise ValueError(f"price cannot be negative: {value}")
    return value


parse_price(0.1) + parse_price(0.2) == Decimal("0.30")   # True
parse_price("2.675")                                     # Decimal('2.68'), half-up
```

| Type | Exact? | Speed | Use for |
| --- | --- | --- | --- |
| `int` | Yes, arbitrary size | Fast for machine-sized values, slower as digits grow | Counts, IDs, cryptography |
| `float` | No | Fastest, hardware | Measurements, science, ML |
| `decimal.Decimal` | Yes for decimal digits, configurable precision | 10-100x slower than float | Money, tax, anything a human checks by hand |
| `fractions.Fraction` | Yes, rational | Slow, numerators grow | Exact ratios, teaching |
| `complex` | No | Fast | Signal processing, maths |

`bool` is a subclass of `int`: `True + True == 2`. That is why `isinstance(True, int)` is `True`, and why validating "an integer" should exclude booleans explicitly when it matters.

### 1.7 Strings, Bytes and Formatting

A `str` is an immutable sequence of Unicode code points. A `bytes` is an immutable sequence of integers 0-255. You **encode** text to bytes and **decode** bytes to text; mixing them raises `TypeError`.

```python
title = "Café"
data = title.encode("utf-8")     # b'Caf\xc3\xa9'  (5 bytes, é takes 2)
data.decode("utf-8")             # 'Café'
len(title), len(data)            # (4, 5)
"é" == "é"                 # False: precomposed vs combining accent
import unicodedata
unicodedata.normalize("NFC", "é") == "é"   # True
"straße".casefold() == "STRASSE".casefold()      # True: use casefold for caseless matching
```

Everyday operations, all returning new strings:

```python
s = "  Fluent Python, 2nd Ed.  "
s.strip()                 # 'Fluent Python, 2nd Ed.'
s.split(",")              # ['  Fluent Python', ' 2nd Ed.  ']
"-".join(["a", "b", "c"]) # 'a-b-c'
"python" in s.lower()     # True
s.strip().removesuffix(" Ed.")   # 'Fluent Python, 2nd'
"abc"[::-1], "abc"[5:10]  # ('cba', '')  slicing never raises IndexError
```

Building a long string with `+=` in a loop can degrade to quadratic time; collect pieces in a list and `"".join(pieces)` once.

**f-strings** evaluate expressions inside `{}` at runtime. Since 3.12 (PEP 701) they are part of the grammar, so you can reuse the outer quote type and nest freely.

```python
name, balance, ratio = "alice", 1420.5, 0.25
f"{name.title()} has ${balance:,.2f}"     # 'Alice has $1,420.50'
f"{ratio:.0%}"                            # '25%'
f"{255:#x} {255:08b} {1234567:_}"         # '0xff 11111111 1_234_567'
f"{name!r:>10}"                           # "   'alice'"  repr, right-aligned in 10
f"{balance * 2 = }"                       # 'balance * 2 = 2841.0'  self-documenting debug
```

| Format spec | Meaning | Example |
| --- | --- | --- |
| `,` or `_` | thousands separator | `f"{1234567:,}"` → `1,234,567` |
| `.2f` | fixed point, 2 decimals | `f"{3.14159:.2f}"` → `3.14` |
| `>10`, `<10`, `^10` | align right, left, centre in width 10 | `f"{'x':^5}"` → `'  x  '` |
| `08` | zero-pad to width 8 | `f"{42:08}"` → `00000042` |
| `%` | multiply by 100, add `%` | `f"{0.256:.1%}"` → `25.6%` |
| `!r`, `!s` | use `repr()` / `str()` | `f"{'a'!r}"` → `'a'` |

**Template strings** (`t"..."`, 3.14+) look like f-strings but produce a `string.templatelib.Template` instead of a `str`. The static parts and the interpolated values stay separate, so a library can escape values before joining them, which f-strings cannot do.

```python
from string.templatelib import Interpolation, Template


def html(template: Template) -> str:
    out = []
    for part in template:
        if isinstance(part, Interpolation):
            out.append(str(part.value).replace("&", "&amp;").replace("<", "&lt;"))
        else:
            out.append(part)
    return "".join(out)


user = "<script>"
html(t"<p>Hello {user}</p>")    # '<p>Hello &lt;script></p>'
```

The starter's `slugify` combines normalisation and a regular expression:

```python
import re
import unicodedata

_NON_WORD = re.compile(r"[^a-z0-9]+")


def slugify(title: str) -> str:
    ascii_only = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    return _NON_WORD.sub("-", ascii_only.lower()).strip("-")


slugify("Café Society, Vol. 2")    # 'cafe-society-vol-2'
```

`NFKD` splits `é` into `e` plus a combining accent; encoding to ASCII with `"ignore"` drops the accent; the compiled regex (built once at import, not per call) replaces every run of other characters with one hyphen.

### 1.8 Booleans, Truthiness and Comparisons

Every object has a truth value. These are **falsy**: `None`, `False`, `0`, `0.0`, `0j`, `Decimal(0)`, `""`, `b""`, and empty containers (`[]`, `()`, `{}`, `set()`, `range(0)`). Everything else is truthy unless its class defines `__bool__` or `__len__` to say otherwise.

```python
bool([]), bool("0"), bool(" ")   # (False, True, True)
items: list[str] = []
if not items:                     # idiomatic emptiness test
    print("nothing to show")
```

`and` and `or` return **one of their operands**, not necessarily a `bool`, and stop as soon as the result is known:

```python
name = "" or "anonymous"        # 'anonymous'
port = None or 8000             # 8000, but 0 or 8000 is also 8000, which is a bug for port 0
count = 0
count = count if count is not None else 10   # explicit None check keeps 0
```

Comparisons chain: `0 < x < 10` means `0 < x and x < 10`, evaluating `x` once. The walrus operator `:=` (3.8+) assigns inside an expression, which removes the "compute, test, compute again" pattern:

```python
import re

if (m := re.search(r"(\d{13})", "ISBN 9780306406157")) is not None:
    print(m.group(1))

# from app/catalog.py
if (book := self._repo.get(key)) is None:
    raise BookNotFoundError(key)
```

Ordering between unrelated types raises: `1 < "2"` is a `TypeError` in Python 3. Equality between unrelated types is simply `False`.

### 1.9 Control Flow: `if`, Loops, Loop `else` and `match`

Blocks are defined by indentation (four spaces by convention, enforced by the parser for consistency within a block). There are no braces and no `switch`.

```python
def classify_member(age: int, is_subscriber: bool) -> str:
    if age < 0:
        raise ValueError("age cannot be negative")
    elif age < 18:
        return "junior"
    elif is_subscriber:
        return "premium"
    else:
        return "standard"
```

`for` iterates over any iterable; there is no C-style index loop. Use `enumerate` for indexes, `zip` for parallel sequences, and `range` for counting.

```python
titles = ["Fluent Python", "Effective Java"]
for i, title in enumerate(titles, start=1):
    print(i, title)

for title, pages in zip(titles, [792, 412], strict=True):   # strict: lengths must match
    print(f"{title}: {pages} pages")

attempts = 0
while attempts < 3:
    attempts += 1
```

A loop can carry an `else` block that runs only when the loop finished **without** `break`. It replaces a "found" flag:

```python
wanted = "9780306406157"
for isbn in ["9781491946008", "9780134685991"]:
    if isbn == wanted:
        print("found")
        break
else:
    print("not on the shelf")
```

**Structural pattern matching** (`match`/`case`, 3.10+) compares the *shape* of a value and binds parts of it to names. The starter uses it to parse shelf commands:

```python
def parse_command(line: str) -> tuple[str, ...]:
    match line.split():
        case ["add", isbn, *title_words] if title_words:
            return ("add", isbn, " ".join(title_words))
        case ["remove" | "rm", isbn]:
            return ("remove", isbn)
        case ["list"]:
            return ("list",)
        case ["find", *words] if words:
            return ("find", " ".join(words))
        case []:
            return ("noop",)
        case [verb, *_]:
            raise ValueError(f"unknown or incomplete command: {verb!r}")
    raise AssertionError("unreachable")
```

```mermaid
flowchart TD
    V["subject: line.split()"] --> C1{"case ['add', isbn, *rest] and guard rest?"}
    C1 -- match --> R1["bind isbn, rest, return"]
    C1 -- no --> C2{"case ['remove' or 'rm', isbn]"}
    C2 -- match --> R2["return remove"]
    C2 -- no --> C3{"case ['list']"}
    C3 -- no --> C4{"case []"}
    C4 -- no --> C5{"case [verb, *_]"}
    C5 -- match --> R5["raise ValueError"]
```

| Pattern | Matches | Binds |
| --- | --- | --- |
| `["add", isbn, *title_words]` | a sequence of 2+ items whose first is `"add"` | `isbn`, `title_words` (list) |
| `"remove" \| "rm"` | either literal | nothing |
| `if title_words` | a guard, checked only after the shape matched | |
| `{"type": "auth", "user": str(name)}` | a mapping with those keys (extra keys allowed) and a `str` value | `name` |
| `Point(x=0, y=y)` | an instance of `Point` with `x == 0` | `y` |
| `_` | anything (wildcard) | nothing |

Two rules catch people out. A bare name in a pattern **always binds**, so `case STATUS_OK:` captures everything instead of comparing with a constant; use a dotted name (`case Status.DONE:`) or a literal. And a `str` subject never matches a sequence pattern, so `match "abc": case [a, b, c]` does not split the string.

Mapping patterns are ideal for routing JSON-like events:

```python
def route_event(event: dict[str, object]) -> str:
    match event:
        case {"type": "auth", "status": "success", "user": str(username)}:
            return f"login: {username}"
        case {"type": "auth", "status": "failure", "code": int(code)} if code >= 500:
            return f"auth backend error {code}"
        case {"type": "transfer", "amount": float(amount)} if amount > 10_000:
            return f"flag for review: {amount:,.2f}"
        case {"type": "transfer", "amount": float(amount)}:
            return f"approved: {amount:,.2f}"
        case _:
            return "unknown event"
```

### 1.10 Type Hints: The Basics

Type hints describe intent for tools such as mypy, pyright and your editor. CPython stores them but **does not enforce them**: `def f(x: int)` happily accepts a string at runtime. Libraries like Pydantic and FastAPI read hints at runtime to validate data, which is how the starter's `BookIn` model rejects bad JSON.

```python
from collections.abc import Iterable


def total_pages(page_counts: Iterable[int], *, minimum: int = 0) -> int:
    return sum(p for p in page_counts if p >= minimum)


price: float = 9.99
tags: list[str] = ["python"]
owner: str | None = None           # PEP 604 union, 3.10+
type Isbn = str                    # PEP 695 type alias, 3.12+
```

| Hint | Meaning |
| --- | --- |
| `list[str]`, `dict[str, int]` | built-in generics (3.9+), no `typing.List` needed |
| `X \| None` | optional value; replaces `Optional[X]` |
| `Iterable[int]`, `Sequence[str]`, `Mapping[K, V]` | accept the widest useful interface from `collections.abc` |
| `Callable[[int], str]` | a function taking an `int`, returning a `str` |
| `Any` | opts out of checking; use sparingly |
| `Self` | the current class, for fluent methods and alternative constructors |

Since 3.14, annotations are evaluated **lazily** (PEP 649/749): a forward reference to a class defined later in the file no longer needs quotes or `from __future__ import annotations`. Read annotations through `annotationlib`, which can return them as strings even when a name is undefined:

```python
from annotationlib import Format, get_annotations


def handler(request: Request) -> Response: ...   # Request and Response not defined yet

get_annotations(handler, format=Format.STRING)   # {'request': 'Request', 'return': 'Response'}
```

Run a checker in CI (`mypy --strict app` or `pyright`) to get value from hints; hints nobody checks drift out of date.

### 1.11 Pitfalls

| Pitfall | Symptom | Fix |
| --- | --- | --- |
| Installing packages into the system Python | `error: externally-managed-environment` (PEP 668) on Debian/Ubuntu/Homebrew | Create a venv; never use `sudo pip`. |
| `pip` and `python` from different interpreters | Package installs fine, then `ModuleNotFoundError` | Always run `python -m pip ...`. |
| Running a package module by path | `ModuleNotFoundError: No module named 'app'` | `python -m app.text` from the project root. |
| Naming your file after a library (`random.py`, `json.py`) | `AttributeError: module 'random' has no attribute 'randint'` | Rename the file and delete its `__pycache__`. |
| Comparing floats with `==` | `0.1 * 3 == 0.3` is `False` | `math.isclose`, or `Decimal` for money. |
| `Decimal(0.1)` | `Decimal('0.1000000000000000055511151231257827021181583404541015625')` | `Decimal("0.1")` or `Decimal(str(x))`. |
| Using `is` to compare values | Works for `256`, fails for `257`; `SyntaxWarning: "is" with 'int' literal` | Use `==`; keep `is` for `None` and sentinels. |
| `x or default` when `0` or `""` is valid | Port 0 or an empty title silently replaced | `default if x is None else x`. |
| Bare name in a `case` | `SyntaxError: name capture 'OK' makes remaining patterns unreachable` | Use `Status.OK` or a literal. |
| Mixing tabs and spaces | `TabError: inconsistent use of tabs and spaces in indentation` | Configure the editor to insert 4 spaces (`.editorconfig` in this repo). |
| Assuming hints are enforced | A `str` flows into `def f(x: int)` and fails far away | Validate at boundaries (Pydantic) and type-check in CI. |
| Reading files without `encoding=` on 3.14 and older | `UnicodeDecodeError: 'charmap' codec can't decode byte 0x9d` on Windows | Pass `encoding="utf-8"`; 3.15 makes it the default. |

### 1.12 Best Practices

- **One venv per project, recreated not repaired**: deleting `.venv` and reinstalling from pinned requirements takes seconds and removes "works on my machine" drift.
- **Pin what you deploy**: `==` pins (or a lockfile) make CI, Docker and production install the same code.
- **Run code as modules (`python -m`)**: imports resolve the same way in the REPL, tests and production.
- **Use `Decimal` built from strings for money**: binary floats cannot represent cents exactly.
- **Prefer f-strings for formatting, t-strings when a renderer must escape values**: both are readable; only templates keep values separate from markup.
- **Compare with `==`, test identity only for `None` and sentinels**: identity of equal values is an implementation detail.
- **Write explicit `None` checks when falsy values are valid**: `0`, `""` and `[]` are real data.
- **Use `enumerate`, `zip(strict=True)` and loop `else` instead of index arithmetic and flags**: fewer off-by-one bugs.
- **Lint and format automatically** (`ruff check`, `ruff format`): style debates end and real problems (unused imports, shadowed builtins) surface.
- **Add type hints to public functions first**: they document the contract and let the checker catch call-site mistakes.

### 1.13 Hands-on Exercise

Add a `parse_isbn10(raw: str) -> str` function to `app/text.py` that accepts an ISBN-10 such as `"0-306-40615-2"`, validates it (weights 10 down to 1, sum divisible by 11, last character may be `X` meaning 10), and returns the equivalent ISBN-13 (`"978"` + first nine digits + a new ISBN-13 check digit). Then extend `parse_command` so that `isbn <value>` returns `("isbn", <13 digits>)`.

Expected behaviour:

```python
>>> parse_isbn10("0-306-40615-2")
'9780306406157'
>>> parse_isbn10("0-306-40615-3")
Traceback (most recent call last):
  ...
app.errors.InvalidIsbnError: invalid ISBN '0-306-40615-3': check digit does not match
>>> parse_command("isbn 0306406152")
('isbn', '9780306406157')
```

Write the tests first in `tests/test_stage1_text.py` next to the existing `normalize_isbn` tests, run `python -m pytest -q tests/test_stage1_text.py`, then implement. The existing `normalize_isbn` in [`app/text.py`](app/text.py) shows the checksum pattern to reuse.

[Back to top ⤴️](#-table-of-contents)

---

## 2. Stage 2: Functions, Data Structures & Modules

Stage 2 covers the tools you use in every Python file: functions and their parameter rules, scope and closures, the four built-in containers and their costs, comprehensions, iterators and generators, the `collections`, `itertools` and `functools` modules, and the import system. Prerequisite: Stage 1. Afterwards you can write [`app/catalog.py`](app/catalog.py) from scratch and explain why each line is shaped the way it is.

```mermaid
flowchart LR
    CALL["call site: f(1, *xs, k=2, **opts)"] --> BIND["bind arguments to parameters"]
    BIND --> FRAME["new frame: locals, cells"]
    FRAME --> BODY["run body"]
    BODY -->|return / raise| CALLER["caller resumes"]
    BODY -->|yield| SUSP["generator frame suspended"]
    SUSP -->|next / send| BODY
```

### 2.1 Defining and Calling Functions

A `def` statement is executed at runtime: it builds a function object (code, defaults, closure cells, annotations) and binds it to a name. Functions are ordinary objects, so you can store them, pass them and return them.

Python has five kinds of parameters, and their order in a signature is fixed:

```python
def create_route(
    path: str,                 # 1. positional-only (before /)
    /,
    method: str = "GET",       # 2. positional-or-keyword
    *handlers: str,            # 3. var-positional: extra positionals packed into a tuple
    timeout: float = 30.0,     # 4. keyword-only (after * or *args)
    **headers: str,            # 5. var-keyword: extra keywords packed into a dict
) -> dict[str, object]:
    return {"path": path, "method": method, "handlers": handlers,
            "timeout": timeout, "headers": headers}


create_route("/books", "POST", "auth", "audit", timeout=5, X_Trace="t-1")
# {'path': '/books', 'method': 'POST', 'handlers': ('auth', 'audit'),
#  'timeout': 5, 'headers': {'X_Trace': 't-1'}}

routes = ["auth", "audit"]
extra = {"X_Cluster": "eu-1"}
create_route("/books", "GET", *routes, **extra)   # unpack at the call site
```

```mermaid
flowchart TD
    A["positional arguments"] --> P1["fill positional-only, then positional-or-keyword, left to right"]
    P1 --> P2{"leftovers?"}
    P2 -- "yes and *args exists" --> T["pack into tuple"]
    P2 -- "yes, no *args" --> E1["TypeError: takes N positional arguments"]
    K["keyword arguments"] --> K1{"name matches a parameter?"}
    K1 -- yes --> K2{"already filled?"}
    K2 -- yes --> E2["TypeError: got multiple values"]
    K1 -- "no and **kwargs exists" --> D["pack into dict"]
    K1 -- "no, no **kwargs" --> E3["TypeError: unexpected keyword argument"]
```

| Syntax | Why it exists |
| --- | --- |
| `/` (positional-only) | Lets you rename a parameter later without breaking callers; mirrors C builtins like `len(obj, /)`. |
| `*` (keyword-only) | Forces callers to name flags: `search("x", status=DONE)` cannot be confused with `search("x", DONE)`. |
| `*args` | Variadic APIs such as `print(*values)`. |
| `**kwargs` | Forwarding options to another function, plugin hooks. |

The starter's `Catalog.search` uses a bare `*` so that every filter must be named:

```python
def search(self, query: str = "", *, status: Status | None = None,
           tags: Iterable[str] = (), where: Predicate | None = None) -> list[Book]: ...

shelf.search("python", status=Status.DONE)   # fine
shelf.search("python", Status.DONE)          # TypeError: takes from 1 to 2 positional arguments
```

A function without `return` returns `None`. Returning several values returns one tuple, which the caller can unpack: `hours, rest = divmod(pages, 40)`.

### 2.2 Default Values and the Mutable Default Trap

Defaults are evaluated **once, when `def` runs**, and stored on the function in `__defaults__`. A mutable default is therefore shared by every call.

```python
def append_to(item: int, bucket: list[int] = []) -> list[int]:   # bug
    bucket.append(item)
    return bucket

append_to(1)   # [1]
append_to(2)   # [1, 2]   the same list again
append_to.__defaults__   # ([1, 2],)


def append_to_fixed(item: int, bucket: list[int] | None = None) -> list[int]:
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
```

The same trap applies to any object built in a default: `def __init__(self, repo=InMemoryRepository())` would give every `Catalog` the same storage. The starter avoids it:

```python
def __init__(self, repo: InMemoryRepository[str, Book] | None = None) -> None:
    self._repo = repo if repo is not None else InMemoryRepository[str, Book]()
```

and a test (`test_separate_catalogs_do_not_share_storage`) proves it. Ruff flags the pattern as `B006`. Two legitimate uses of definition-time evaluation remain: caching an expensive constant (`def f(x, _table=build_table())`) and binding a loop variable early (2.3).

### 2.3 Scope, LEGB and Closures

When Python meets an unqualified name it searches four scopes in order: **L**ocal (the current function), **E**nclosing (outer functions, innermost first), **G**lobal (the module) and **B**uilt-in. The compiler decides at compile time which scope a name belongs to: **any assignment to a name inside a function makes it local to that function**, unless declared `global` or `nonlocal`.

```mermaid
flowchart TD
    N["name lookup: x"] --> L{"Local: assigned in this function?"}
    L -- yes --> LF["LOAD_FAST from the frame"]
    L -- no --> E{"Enclosing: assigned in an outer function?"}
    E -- yes --> EC["LOAD_DEREF from a cell"]
    E -- no --> G{"Global: module dict has x?"}
    G -- yes --> GV["LOAD_GLOBAL"]
    G -- no --> B{"Built-ins has x?"}
    B -- yes --> BV["e.g. len, print"]
    B -- no --> NE["NameError"]
```

```python
counter = 0

def broken() -> None:
    counter += 1        # UnboundLocalError: assignment makes counter local

def make_counter():
    count = 0
    def increment() -> int:
        nonlocal count  # rebind the enclosing variable, not a new local
        count += 1
        return count
    return increment

tick = make_counter()
tick(), tick()          # (1, 2)
tick.__closure__[0].cell_contents   # 2: the captured cell
```

A **closure** is a function that keeps references to variables of an enclosing function after that function has returned. It captures the **variable** (a cell), not the value at creation time. That is why this classic bug happens:

```python
funcs = [lambda: i for i in range(3)]
[f() for f in funcs]          # [2, 2, 2]: all share one i

funcs = [lambda i=i: i for i in range(3)]     # bind the current value as a default
[f() for f in funcs]          # [0, 1, 2]

from functools import partial
funcs = [partial(lambda i: i, i) for i in range(3)]   # or freeze it with partial
```

Use `global` rarely: module-level mutable state makes tests order-dependent. Pass state in, return results out, or wrap it in an object.

### 2.4 First-Class Functions, Lambdas and Decorators

Because functions are objects, the starter can accept a filter as a parameter:

```python
long_books = shelf.search(where=lambda b: b.pages > 400)
```

A `lambda` is an anonymous single-expression function. Use it for short keys and callbacks (`sorted(books, key=lambda b: b.title)`); give anything longer a `def` and a name so it shows up in tracebacks.

A **decorator** is a callable that takes a function and returns a replacement. `@timed` above a `def` means `fn = timed(fn)`.

```python
import functools
import time
from collections.abc import Callable


def timed[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    @functools.wraps(fn)                    # copy __name__, __doc__, __wrapped__
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            print(f"{fn.__name__} took {time.perf_counter() - start:.4f}s")
    return wrapper


def retry(times: int) -> Callable[[Callable[..., object]], Callable[..., object]]:
    """A decorator factory: retry(3) returns the actual decorator."""
    def decorate(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except ConnectionError:
                    if attempt == times:
                        raise
        return wrapper
    return decorate


@timed
def total_pages(n: int) -> int:
    return sum(range(n))

total_pages(1_000_000)     # prints: total_pages took 0.0123s
total_pages.__name__       # 'total_pages' thanks to wraps
```

| Line / API | Role | What happens at runtime |
| :--- | :--- | :--- |
| `def timed[**P, R]` | PEP 695 generic with a `ParamSpec` | Type checkers know `wrapper` accepts exactly the arguments of `fn` and returns its type. No runtime cost. |
| `@functools.wraps(fn)` | Preserve metadata | Without it, every decorated function is named `wrapper`, which breaks logs, `help()` and pytest output. |
| `try ... finally` | Timing that survives exceptions | The elapsed time prints even when `fn` raises. |
| `retry(3)` | Decorator factory | Called first with the configuration; its return value is the decorator applied to the function. |
| `@timed` on `total_pages` | Application | Runs once, at definition time; afterwards the name points at `wrapper`. |

Stacked decorators apply bottom-up: `@a @b def f` is `f = a(b(f))`.

### 2.5 Lists and Tuples

A `list` is a dynamic array of pointers to objects. Appending is amortised O(1) because CPython over-allocates: on CPython 3.14 the capacity goes 0, 4, 8, 16, 24, 32, 40 as you append (you can watch it with `sys.getsizeof`). Inserting or deleting at the front shifts every pointer, O(n).

```python
books = ["Fluent Python", "Effective Java", "SICP"]
books.append("TAOCP")          # O(1) amortised
books.insert(0, "K&R")         # O(n)
books.pop()                    # O(1) from the end
books.pop(0)                   # O(n) from the front: use collections.deque for queues
"SICP" in books                # O(n) scan: use a set for repeated membership tests

books[1:3]                     # slice: a new list (shallow copy)
books[::-1]                    # reversed copy
books[-1]                      # last item
first, *middle, last = [1, 2, 3, 4, 5]   # extended unpacking: middle == [2, 3, 4]

books.sort(key=str.casefold)   # in place, returns None
ranked = sorted(books, key=len, reverse=True)   # new list, any iterable
```

`list.sort()` and `sorted()` use Timsort (Powersort's merge policy since 3.11): stable, O(n log n), and very fast on partly sorted data. Stability lets you sort by several keys in passes, or with a tuple key as the starter does: `sorted(results, key=lambda b: (b.author.casefold(), b.title.casefold()))`.

A `tuple` is an immutable sequence. Use it for fixed-size records and multiple return values; it is hashable when its items are, so it can be a dict key: `distances[("AMS", "LHR")] = 357`. A one-element tuple needs a trailing comma: `(1,)`.

| Operation | `list` | `tuple` | `collections.deque` |
| --- | --- | --- | --- |
| index `x[i]` | O(1) | O(1) | O(n) in the middle |
| append / pop at end | O(1) amortised | n/a | O(1) |
| append / pop at front | O(n) | n/a | O(1) |
| `in` | O(n) | O(n) | O(n) |
| hashable | no | if items are | no |

**Copies are shallow by default.** `list(x)`, `x[:]` and `copy.copy(x)` copy the outer list but share the inner objects; `copy.deepcopy(x)` recursively copies, using a memo dict so shared and cyclic references are preserved.

```python
import copy

grid = [[0, 0], [0, 0]]
shallow = list(grid)
shallow[0][0] = 9
grid[0][0]            # 9: inner lists are shared

bad = [[0] * 2] * 2   # two references to ONE inner list
bad[0][0] = 1
bad                   # [[1, 0], [1, 0]]
good = [[0] * 2 for _ in range(2)]
```

### 2.6 Dicts and Sets

A `dict` is a hash table. Lookups, inserts and deletes are O(1) on average. Since 3.7, iteration order is insertion order (a language guarantee). Keys must be hashable: their `__hash__` must not change while they are in the dict, which is why lists cannot be keys.

```mermaid
flowchart LR
    K["key 'isbn'"] --> H["hash(key)"]
    H --> I["index = hash masked by table_size - 1"]
    I --> S{"slot used?"}
    S -- "empty" --> MISS["KeyError / insert here"]
    S -- "same hash and key == stored key" --> HIT["return value"]
    S -- "different key" --> PROBE["perturbed probe to next slot"]
    PROBE --> S
```

CPython stores entries in a compact array in insertion order plus a sparse index table, which is both the reason for ordered iteration and why dicts use less memory than before 3.6.

```python
profile = {"id": 1001, "email": "a@example.com"}
profile["roles"] = ["admin"]
profile.get("department", "Engineering")     # default instead of KeyError
profile.setdefault("tags", []).append("vip") # insert-if-missing, then mutate
{**profile, "id": 1002}                      # merged copy, right side wins
profile | {"active": True}                   # same with the | operator (3.9+)
for key, value in profile.items(): ...
{v: k for k, v in {"a": 1, "b": 2}.items()}  # invert a mapping
```

Mutating a dict while iterating over it raises `RuntimeError: dictionary changed size during iteration`. Iterate over `list(d)` if you must delete. The starter's repository returns `iter(list(self._items.values()))` for exactly this reason, and `test_iterating_while_deleting_is_safe` covers it.

A `set` is a hash table without values: O(1) membership, automatic de-duplication, and set algebra.

```python
active = {101, 102, 103, 101}      # {101, 102, 103}
required = {102, 104}
required - active                  # {104}        difference
active & required                  # {102}        intersection
active | required                  # union
active ^ required                  # symmetric difference
{"python"} <= {"python", "advanced"}   # True: subset test, used by Catalog.search for tags
empty = set()                      # {} is an empty dict, not a set
```

Use `frozenset` for an immutable, hashable set (the starter stores `Book.tags` as one so `Book` stays hashable) and, from 3.15, `frozendict` for an immutable mapping.

### 2.7 Comprehensions and Generator Expressions

A comprehension builds a container from an iterable in one expression. It reads as "expression for item in iterable if condition", and clauses nest left to right like the equivalent loops.

```python
squares = [n * n for n in range(10) if n % 2 == 0]          # list
by_isbn = {b.isbn: b for b in books}                        # dict
authors = {b.author for b in books}                         # set
pairs = [(a, t) for a in "AB" for t in (1, 2)]              # [('A', 1), ('A', 2), ('B', 1), ('B', 2)]
pages = sum(b.pages for b in books)                         # generator expression: no list built
```

The starter's search stacks several `if` clauses, each of which must pass:

```python
results = [
    b
    for b in self
    if needle in b.title.casefold() or needle in b.author.casefold()
    if status is None or b.status is status
    if wanted_tags <= b.tags
    if where is None or where(b)
]
```

| Form | Builds | Memory | Use when |
| --- | --- | --- | --- |
| `[... for ...]` | list | all items at once | you need indexing, `len`, or several passes |
| `(... for ...)` | generator | one item at a time | you feed `sum`, `any`, `max`, `"".join` or a loop once |
| `{k: v for ...}` | dict | all items | building a lookup table |
| explicit `for` loop | anything | your choice | the body has side effects, `try`, or more than one statement |

Since 3.12 (PEP 709), list, dict and set comprehensions are inlined into the enclosing function instead of running as a hidden nested function, which makes them faster; the loop variable is still not visible after the comprehension. Since 3.15 (PEP 798) you can unpack inside them: `[*row for row in grid]`.

Keep comprehensions short. When one needs a comment to be understood, turn it into a loop or a named helper.

### 2.8 Iterators and Generators

The **iterator protocol** is what `for` uses: `iter(obj)` calls `obj.__iter__()` to get an iterator, and the loop calls `next(it)` (`it.__next__()`) until it raises `StopIteration`. An *iterable* can be iterated many times; an *iterator* is a one-shot cursor.

```python
it = iter([10, 20])
next(it), next(it)      # (10, 20)
next(it, "done")        # 'done': default instead of StopIteration

class Countdown:
    def __init__(self, start: int) -> None:
        self.start = start
    def __iter__(self):
        n = self.start
        while n > 0:
            yield n        # __iter__ written as a generator: a fresh iterator each time
            n -= 1

list(Countdown(3)), list(Countdown(3))   # ([3, 2, 1], [3, 2, 1])
```

A **generator function** contains `yield`. Calling it runs nothing; it returns a generator object. Each `next()` resumes the frame until the next `yield`, then suspends it again with all local variables intact.

```mermaid
stateDiagram-v2
    [*] --> Created: gen = pages(2)
    Created --> Running: next(gen)
    Running --> Suspended: yield chunk
    Suspended --> Running: next(gen)
    Running --> Closed: return / StopIteration
    Suspended --> Closed: gen.close()
    Running --> Closed: exception propagates
    Closed --> [*]
```

```python
from itertools import batched


def pages(self, size: int) -> Iterator[list[Book]]:
    if size < 1:
        raise ValueError("page size must be at least 1")
    for chunk in batched(self.search(), size):
        yield list(chunk)
```

Note that the `ValueError` is raised on the first `next()`, not when `pages(0)` is called: generator bodies do not start until iterated. The starter's test checks exactly that with `next(shelf.pages(0))`. If you need eager validation, split it into a normal function that validates and returns an inner generator.

Generators compose into lazy pipelines that process files larger than memory:

```python
from collections.abc import Iterable, Iterator


def read_lines(path: str) -> Iterator[str]:
    with open(path, encoding="utf-8") as fh:
        yield from fh                      # delegate to the file iterator


def parse(lines: Iterable[str]) -> Iterator[tuple[str, int]]:
    for line in lines:
        isbn, pages = line.rstrip("\n").split(",")
        yield isbn, int(pages)


def long_ones(rows: Iterable[tuple[str, int]], minimum: int) -> Iterator[str]:
    return (isbn for isbn, pages in rows if pages >= minimum)


# Nothing is read until the loop pulls the first item; memory stays flat.
for isbn in long_ones(parse(read_lines("books.csv")), 400):
    print(isbn)
```

Generators can also receive values: `value = yield result` pauses, and `gen.send(x)` resumes with `value = x`. This is how coroutines were built before `async def`:

```python
def running_total():
    total = 0.0
    while True:
        incoming = yield total
        if incoming is None:
            break
        total += incoming

acc = running_total()
next(acc)          # prime: run to the first yield, returns 0.0
acc.send(10)       # 10.0
acc.send(25)       # 35.0
acc.close()        # raises GeneratorExit inside, runs finally blocks
```

### 2.9 The `collections` Module

```mermaid
flowchart TD
    C["collections"] --> CT["Counter: multiset, most_common"]
    C --> DD["defaultdict: factory for missing keys"]
    C --> DQ["deque: O(1) at both ends, maxlen"]
    C --> NT["namedtuple: tuple with field names"]
    C --> CM["ChainMap: layered lookups"]
    C --> OD["OrderedDict: move_to_end, popitem(last=False)"]
```

```python
from collections import ChainMap, Counter, OrderedDict, defaultdict, deque, namedtuple

# defaultdict: group without "if key not in d"
length_groups = defaultdict(list)
for word in ["python", "go", "rust", "node", "fastapi"]:
    length_groups[len(word)].append(word)
dict(length_groups)    # {6: ['python'], 2: ['go'], 4: ['rust', 'node'], 7: ['fastapi']}

# Counter: frequencies, arithmetic, top-N
sales = Counter(["apple", "orange", "apple", "banana", "apple"])
sales.most_common(2)                       # [('apple', 3), ('orange', 1)]
sales + Counter(["banana", "banana"])      # Counter({'apple': 3, 'banana': 3, 'orange': 1})

# deque: sliding windows and queues
window = deque(maxlen=3)
for i in range(1, 6):
    window.append(i)       # oldest item falls off the left
list(window)               # [3, 4, 5]
window.appendleft(0)       # O(1), unlike list.insert(0, ...)

# namedtuple: a lightweight immutable record
Point = namedtuple("Point", ["x", "y"])
p = Point(10, 20)
p.x, p[1], p._replace(x=0)  # (10, 20, Point(x=0, y=20))

# ChainMap: CLI args override env vars override defaults, without copying
settings = ChainMap({"port": 9000}, {"port": 8000, "debug": False})
settings["port"], settings["debug"]   # (9000, False)

# OrderedDict: still useful for LRU logic
lru = OrderedDict(a=1, b=2, c=3)
lru.move_to_end("a")
lru.popitem(last=False)    # ('b', 2): evict the least recently used
```

The starter's `Catalog.by_author` and `Catalog.stats` use `defaultdict` and `Counter`:

```python
def stats(self) -> dict[str, object]:
    books = list(self)
    tag_counts = Counter(tag for b in books for tag in b.tags)
    status_counts = Counter(b.status.value for b in books)
    total_value = sum((b.price for b in books), start=Decimal("0.00"))
    return {
        "books": len(books),
        "pages": sum(b.pages for b in books),
        "value": str(total_value),
        "by_status": {s.value: status_counts.get(s.value, 0) for s in Status},
        "top_tags": tag_counts.most_common(3),
    }
```

`sum(..., start=Decimal("0.00"))` matters: the default start is the integer `0`, which works with `Decimal` but would return `0` (an `int`) for an empty shelf instead of `Decimal("0.00")`.

### 2.10 `itertools` and `functools`

`itertools` provides lazy building blocks that combine without intermediate lists.

```python
import itertools

list(itertools.batched(range(10), 3))            # [(0, 1, 2), (3, 4, 5), (6, 7, 8), (9,)]  3.12+
list(itertools.pairwise([10, 15, 12, 20]))       # [(10, 15), (15, 12), (12, 20)]          3.10+
list(itertools.islice(itertools.count(10, 2.5), 3))   # [10, 12.5, 15.0]
list(itertools.chain(["a"], ["b", "c"]))         # ['a', 'b', 'c']
list(itertools.accumulate([1, 2, 3, 4]))         # [1, 3, 6, 10]
list(itertools.product([1, 2], "xy"))            # [(1, 'x'), (1, 'y'), (2, 'x'), (2, 'y')]
list(itertools.permutations("ABC", 2))           # order matters: 6 pairs
list(itertools.combinations("ABC", 2))           # order ignored: 3 pairs
list(itertools.zip_longest("ab", "xyz", fillvalue="-"))   # [('a','x'), ('b','y'), ('-','z')]

orders = [{"status": "DONE", "amount": 100}, {"status": "PENDING", "amount": 50},
          {"status": "DONE", "amount": 250}]
key = lambda o: o["status"]
{status: sum(o["amount"] for o in group)
 for status, group in itertools.groupby(sorted(orders, key=key), key=key)}
# {'DONE': 350, 'PENDING': 50}
```

`groupby` only groups **adjacent** equal keys, so sort by the same key first. `itertools.batched(..., strict=True)` (3.13+) raises if the last batch is short.

`functools` works on functions:

```python
import functools


@functools.cache                       # unbounded memoisation (3.9+)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)

fib(100)                               # 354224848179261915075, instantly
fib.cache_info()                       # CacheInfo(hits=98, misses=101, maxsize=None, currsize=101)


@functools.lru_cache(maxsize=1024)     # bounded: evicts least recently used
def load_cover(isbn: str) -> bytes: ...


square = functools.partial(pow, exp=2)
square(9)                              # 81


@functools.singledispatch
def to_json(value: object) -> str:
    raise TypeError(f"cannot serialise {type(value).__name__}")

@to_json.register
def _(value: int) -> str:
    return str(value)

@to_json.register
def _(value: list) -> str:
    return "[" + ",".join(to_json(v) for v in value) + "]"

to_json([1, [2, 3]])                   # '[1,[2,3]]'

functools.reduce(lambda acc, x: acc * x, [1, 2, 3, 4], 1)   # 24
```

| Tool | Use it for | Watch out for |
| --- | --- | --- |
| `cache` / `lru_cache` | pure functions with hashable arguments | caches on methods keep `self` alive; arguments must be hashable |
| `partial` | pre-binding configuration | prefer a small `def` when it reads better |
| `singledispatch` | behaviour chosen by the first argument's type | dispatch follows the MRO; register the most specific types |
| `wraps` | every decorator | forgetting it breaks introspection |
| `reduce` | folds without a natural built-in | `sum`, `math.prod`, `any`, `all` are clearer when they fit |
| `cached_property` | compute-once attributes | needs an instance `__dict__`, so not with `__slots__` alone |

### 2.11 Modules, Packages and Imports

A **module** is a `.py` file; a **package** is a directory of modules, usually with an `__init__.py`. `import app.catalog` does three things: find the module, execute it once, and cache the resulting module object in `sys.modules`.

```mermaid
sequenceDiagram
    participant Code as import app.catalog
    participant Cache as sys.modules
    participant Finders as sys.meta_path finders
    participant Loader as SourceFileLoader
    Code->>Cache: "app.catalog" present?
    Cache-->>Code: no
    Code->>Finders: find_spec("app.catalog") along sys.path
    Finders-->>Code: ModuleSpec(origin="app/catalog.py")
    Code->>Loader: create module, exec source (or cached .pyc)
    Loader->>Cache: store module before running its body
    Loader-->>Code: module object bound to the name app
```

```python
import app.catalog                    # binds the name "app"; use app.catalog.Catalog
from app.catalog import Catalog, seed # binds Catalog and seed directly
from app import models as m           # alias
from . import errors                  # relative import, only inside a package

import sys
sys.path[:3]                          # where imports are searched, in order
app.catalog.__file__                  # the source path
app.catalog.__spec__.cached           # the .pyc path under __pycache__
```

| Concept | Meaning |
| --- | --- |
| `sys.path` | List of directories searched: the script's directory (or cwd with `-m`), `PYTHONPATH`, the standard library, then `site-packages` of the active venv. |
| `__init__.py` | Runs when the package is first imported; the starter keeps it to a docstring and `__version__`. |
| Namespace package | A directory without `__init__.py`; can be split across several locations. Useful for plugins, confusing by accident. |
| `__all__` | Controls `from module import *` and documents the public API. |
| `__pycache__/*.pyc` | Cached bytecode, keyed by interpreter version; recompiled when the source changes. |
| `importlib.reload(m)` | Re-executes a module; old references keep the old objects. Development only. |

**Circular imports.** Because a module is placed in `sys.modules` before its body runs, `a` importing `b` while `b` imports `a` gives `b` a half-initialised `a`. The symptom is `ImportError: cannot import name 'X' from partially initialized module 'a' (most likely due to a circular import)`. Fix it by moving shared code into a third module (the starter's `errors.py` exists partly for this), importing inside the function that needs it, or importing the module instead of the name (`import a` then `a.X` at call time).

**Lazy imports (3.15).** `lazy import heavy_module` at module level defers loading until first use (PEP 810, see V.3). Before 3.15 the same effect needed an import inside a function or `importlib.util.LazyLoader`. Profile startup with `python -X importtime -m app 2> imports.log` to see which imports are worth deferring.

The `if TYPE_CHECKING:` block imports names only for type checkers, avoiding runtime cycles caused purely by annotations:

```python
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.catalog import Catalog   # never executed at runtime


def report(shelf: "Catalog") -> str:  # with 3.14 lazy annotations the quotes are optional
    return f"{len(shelf)} books"
```

### 2.12 Pitfalls

| Pitfall | Symptom | Fix |
| --- | --- | --- |
| Mutable default argument | State leaks between calls; `append_to(2)` returns `[1, 2]` | `None` default, create inside; ruff `B006`. |
| Assigning to an outer name inside a function | `UnboundLocalError: cannot access local variable 'counter' where it is not associated with a value` | `nonlocal`/`global`, or return the new value. |
| Late-binding closures in a loop | Every callback sees the last loop value | `lambda i=i: ...` or `functools.partial`. |
| Decorator without `functools.wraps` | Logs and tracebacks all say `wrapper`; `help()` shows the wrong docstring | Always wrap. |
| `[[0] * n] * m` | Changing one row changes every row | `[[0] * n for _ in range(m)]`. |
| Modifying a dict or list while iterating it | `RuntimeError: dictionary changed size during iteration`, or skipped list items | Iterate over a copy, or build a new container. |
| `list.pop(0)` / `insert(0, x)` in a loop | Quadratic slowdown on big inputs | `collections.deque`. |
| `x in big_list` inside a loop | O(n*m) time | Convert to a `set` once. |
| Reusing an exhausted iterator | Second loop silently does nothing | Materialise with `list()` or call the generator function again. |
| Expecting a generator to validate eagerly | Error appears far from the call | Validate in a wrapper function before returning the generator. |
| `groupby` on unsorted data | The same key appears in several groups | `sorted(data, key=k)` first. |
| `lru_cache` on a method | Instances never freed; memory grows | Cache a module-level function, or use `cached_property`. |
| Circular imports | `ImportError: cannot import name ... partially initialized module` | Move shared code to a leaf module; import modules, not names. |
| Shadowing built-ins (`list = [...]`, `id = 5`) | `TypeError: 'list' object is not callable` later | Pick another name; ruff `A001`. |

### 2.13 Best Practices

- **Make flags keyword-only with `*`**: call sites document themselves and positional mix-ups become impossible.
- **Accept abstract types, return concrete ones**: take `Iterable[Book]`, return `list[Book]`, so callers can pass generators and still index the result.
- **Prefer comprehensions and generator expressions to manual `append` loops**: they are shorter, faster, and have no leftover loop variables.
- **Stream with generators when the input is large or unbounded**: memory stays constant and work starts immediately.
- **Pick the container by its operations**: `set` for membership, `deque` for queues, `dict` for lookup, `list` for ordered data you index.
- **Use `Counter`, `defaultdict` and `itertools` instead of hand-rolled bookkeeping**: they are tested, fast C code with clear names.
- **Keep module import side effects minimal**: no network calls, no file writes, no heavy computation at import time; tests and tools import your modules too.
- **Import modules, not deep names, across package boundaries**: it avoids most circular-import failures and keeps monkeypatching in tests predictable.
- **Decorate with `functools.wraps` and type them with `ParamSpec`**: introspection, debuggers and type checkers keep working.

### 2.14 Hands-on Exercise

Add two methods to `Catalog` in [`app/catalog.py`](app/catalog.py):

1. `iter_by_tag(self) -> Iterator[tuple[str, list[str]]]`, a generator that yields `(tag, sorted titles)` pairs in alphabetical tag order, using `itertools.groupby` over a list of `(tag, title)` pairs.
2. `import_csv(self, lines: Iterable[str]) -> int`, which parses lines of `isbn,title,author,pages` (skipping blank lines and lines starting with `#`) with a generator pipeline, adds every book through `add_many` so a bad row rolls the whole import back, and returns the number of books added.

Expected behaviour with the seed shelf:

```python
>>> shelf = seed()
>>> list(shelf.iter_by_tag())
[('advanced', ['Fluent Python']), ('java', ['Effective Java']),
 ('math', ['Signals and Systems']), ('python', ['Fluent Python'])]
>>> shelf.import_csv(["# isbn,title,author,pages", "", "9781492056355,New Book,Ann,320"])
1
>>> shelf.import_csv(["9780000000002,A,B,10", "not-a-row"])
Traceback (most recent call last):
  ...
ValueError: not enough values to unpack (expected 4, got 1)
>>> len(shelf)
4
```

Write the tests in `tests/test_stage2_catalog.py` first. `add_many` and `transaction()` in the same file already give you the all-or-nothing behaviour.

[Back to top ⤴️](#-table-of-contents)

---

## 3. Stage 3: Classes, Object Model, Memory & Errors

Stage 3 explains what Python objects are and how they behave: classes and the data model, attribute lookup and descriptors, inheritance and the MRO, dataclasses and enums, protocols and generics, class creation hooks, memory management, exceptions and context managers. Prerequisite: Stages 1 and 2. Afterwards you can design domain types like [`app/models.py`](app/models.py), [`app/errors.py`](app/errors.py) and [`app/repository.py`](app/repository.py), and predict what CPython does with them in memory.

```mermaid
classDiagram
    class Book {
        +str isbn
        +str title
        +str author
        +int pages
        +Decimal price
        +Status status
        +frozenset tags
        +with_status(status) Book
        +to_dict() dict
    }
    class Status {
        <<StrEnum>>
        WANT
        READING
        DONE
    }
    class Repository {
        <<Protocol>>
        +get(key) V
        +put(key, value)
        +delete(key) bool
    }
    class InMemoryRepository
    class Catalog {
        +add(book) Book
        +search(query) list
        +transaction()
    }
    Book --> Status
    InMemoryRepository ..|> Repository : satisfies structurally
    Catalog o-- InMemoryRepository
    Catalog --> Book
```

### 3.1 Classes and Instances

A `class` statement runs its body as code, collects the resulting names into a namespace, and calls the metaclass (`type` by default) to build a class object. Calling the class creates an instance in two steps: `__new__` allocates the object, then `__init__` initialises it.

```python
class BankAccount:
    """Encapsulation, class attributes, properties, class and static methods."""

    MINIMUM_DEPOSIT = 10.00          # class attribute: shared by all instances
    _accounts_created = 0

    def __init__(self, holder: str, initial_deposit: float = 10.00) -> None:
        if initial_deposit < self.MINIMUM_DEPOSIT:
            raise ValueError(f"initial deposit must be at least {self.MINIMUM_DEPOSIT:.2f}")
        self.holder = holder             # public instance attribute
        self._balance = initial_deposit  # "internal" by convention only
        self.__pin = 1234                # name-mangled to _BankAccount__pin
        BankAccount._accounts_created += 1

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("balance cannot be negative")
        self._balance = value

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount
        return self._balance

    @classmethod
    def accounts_created(cls) -> int:     # receives the class
        return cls._accounts_created

    @staticmethod
    def compound(principal: float, rate: float, years: int) -> float:   # receives nothing
        return principal * (1 + rate) ** years

    def __repr__(self) -> str:
        return f"BankAccount(holder={self.holder!r}, initial_deposit={self._balance!r})"


class SavingsAccount(BankAccount):
    def __init__(self, holder: str, initial_deposit: float, apy: float = 0.045) -> None:
        super().__init__(holder, initial_deposit)   # run the parent initialiser
        self.apy = apy

    def apply_monthly_yield(self) -> float:
        earned = self._balance * self.apy / 12
        self.deposit(earned)
        return earned
```

| Line / API | Role | What happens at runtime |
| :--- | :--- | :--- |
| `MINIMUM_DEPOSIT = 10.00` | Class attribute | Stored in `BankAccount.__dict__`. `self.MINIMUM_DEPOSIT` finds it by falling back from the instance to the class. |
| `self.holder = holder` | Instance attribute | Stored per instance. Assigning `self.MINIMUM_DEPOSIT = 0` would create a shadowing instance attribute, not change the class. |
| `self._balance` | Convention | A single underscore means "internal"; nothing enforces it. |
| `self.__pin` | Name mangling | Rewritten at compile time to `self._BankAccount__pin` so subclasses do not clash by accident. It is not security. |
| `@property` / `.setter` | Managed attribute | `acc.balance = -5` calls the setter, which validates. Callers keep plain attribute syntax. |
| `@classmethod` | Alternative constructors, class-wide state | Called as `BankAccount.accounts_created()`; in a subclass, `cls` is the subclass. |
| `@staticmethod` | Namespaced function | No implicit first argument. |
| `super().__init__(...)` | Cooperative initialisation | Calls the next class in the MRO (3.4), not necessarily the direct parent. |

`self` is not a keyword: a method is a function whose first parameter receives the instance because functions are descriptors (3.3) that bind themselves when accessed through an instance. `acc.deposit(5)` is `BankAccount.deposit(acc, 5)`.

### 3.2 Dunder Methods and the Data Model

Python's syntax maps to "dunder" (double underscore) methods. Implement the right ones and your objects work with built-in functions, operators and statements.

| You write | Python calls | Starter example |
| --- | --- | --- |
| `repr(x)`, REPL echo | `x.__repr__()` | dataclass-generated `Book.__repr__` |
| `str(x)`, `print(x)`, `f"{x}"` | `x.__str__()` (falls back to `__repr__`) | `BookNotFoundError.__str__` |
| `len(x)` | `x.__len__()` | `Catalog.__len__` |
| `for i in x` | `x.__iter__()` | `Catalog.__iter__` |
| `k in x` | `x.__contains__(k)` (falls back to iteration) | `Catalog.__contains__` |
| `x == y` | `x.__eq__(y)`, then `y.__eq__(x)` if `NotImplemented` | dataclass-generated `Book.__eq__` |
| `hash(x)`, dict key | `x.__hash__()` | `frozen=True` generates it |
| `x[k]`, `x[k] = v` | `__getitem__`, `__setitem__` | `InMemoryRepository` uses `get`/`put` instead |
| `x + y` | `x.__add__(y)`, then `y.__radd__(x)` | |
| `with x:` | `__enter__` / `__exit__` | `Catalog.transaction()` via `@contextmanager` |
| `bool(x)`, `if x:` | `__bool__`, then `__len__` | an empty `Catalog` is falsy because `__len__` returns 0 |

```python
from functools import total_ordering


@total_ordering                      # derive <=, >, >= from __eq__ and __lt__
class Version:
    def __init__(self, text: str) -> None:
        self.parts = tuple(int(p) for p in text.split("."))

    def __repr__(self) -> str:
        return f"Version({'.'.join(map(str, self.parts))!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Version):
            return NotImplemented     # let Python try the other operand
        return self.parts == other.parts

    def __lt__(self, other: "Version") -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts < other.parts

    def __hash__(self) -> int:
        return hash(self.parts)       # equal objects must hash equal


sorted([Version("3.15"), Version("3.9"), Version("3.14")])
# [Version('3.9'), Version('3.14'), Version('3.15')]: numeric, not string, order
```

Return `NotImplemented` (not `False`, not an exception) from binary dunders for unsupported types. If you define `__eq__` without `__hash__`, Python sets `__hash__ = None` and instances become unhashable, which is the correct default for mutable objects.

### 3.3 Attribute Lookup, Properties and the Descriptor Protocol

`obj.attr` is handled by `type(obj).__getattribute__`, which for normal objects follows this order:

```mermaid
flowchart TD
    Start["obj.attr"] --> D1{"found on type(obj).__mro__ and is a data descriptor?"}
    D1 -- yes --> G1["return descriptor.__get__(obj, type(obj))"]
    D1 -- no --> D2{"in obj.__dict__?"}
    D2 -- yes --> G2["return obj.__dict__['attr']"]
    D2 -- no --> D3{"found on the type?"}
    D3 -- "non-data descriptor, e.g. function" --> G3["return descriptor.__get__(obj, type) (bound method)"]
    D3 -- "plain class attribute" --> G4["return it"]
    D3 -- no --> D4{"type defines __getattr__?"}
    D4 -- yes --> G5["return __getattr__('attr')"]
    D4 -- no --> E["raise AttributeError"]
```

A **descriptor** is an object with `__get__`, and optionally `__set__`/`__delete__`, stored as a class attribute. A **data descriptor** defines `__set__` or `__delete__` and wins over the instance dict; a **non-data descriptor** (only `__get__`, like functions and `classmethod`) can be shadowed by an instance attribute. `property`, `classmethod`, `staticmethod`, `__slots__` members and methods are all descriptors.

```python
class Bounded:
    """A reusable validated attribute, like a property you can share between classes."""

    def __init__(self, minimum: int, maximum: int) -> None:
        self.minimum, self.maximum = minimum, maximum

    def __set_name__(self, owner: type, name: str) -> None:
        self.public = name
        self.private = f"_{name}"          # where the value lives on each instance

    def __get__(self, instance: object, owner: type | None = None):
        if instance is None:
            return self                    # accessed on the class: return the descriptor
        return getattr(instance, self.private)

    def __set__(self, instance: object, value: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{self.public} must be an int, got {type(value).__name__}")
        if not self.minimum <= value <= self.maximum:
            raise ValueError(f"{self.public} must be between {self.minimum} and {self.maximum}")
        setattr(instance, self.private, value)


class Shelf:
    capacity = Bounded(1, 500)
    height_cm = Bounded(10, 300)

    def __init__(self, capacity: int, height_cm: int) -> None:
        self.capacity = capacity          # goes through Bounded.__set__
        self.height_cm = height_cm


s = Shelf(40, 180)
s.capacity = 1000     # ValueError: capacity must be between 1 and 500
Shelf.capacity        # <Bounded object ...>
```

| Line / API | Role | What happens at runtime |
| :--- | :--- | :--- |
| `__set_name__` | Learn the attribute name | Called once when the `Shelf` class body finishes, with `owner=Shelf, name="capacity"`. |
| `instance is None` branch | Class access | `Shelf.capacity` calls `__get__(None, Shelf)`; returning `self` lets tools introspect it. |
| `__set__` | Validation on every assignment | Because `__set__` exists this is a data descriptor, so it runs even though the instance has a `_capacity` entry. |
| `self.private` | Storage | Values live on each instance; storing them on the descriptor would share one value across all shelves. |

The lab module `src/runtime/metaprogramming.py` contains a fuller `ValidatedField` with type and range checks. `__getattr__` (only for missing attributes) is the right hook for proxies and lazy loading; overriding `__getattribute__` (every access) is rarely needed and easy to make recursive.

### 3.4 Inheritance, `super()` and the MRO

With multiple inheritance, Python needs one order in which to search classes: the **method resolution order**, computed by the **C3 linearisation** algorithm (used since Python 2.3). C3 guarantees that a class comes before its parents, that the left-to-right order of bases is kept, and that the order is monotonic (consistent with the parents' own MROs).

```text
L(C) = [C] + merge(L(B1), L(B2), ..., L(Bn), [B1, B2, ..., Bn])
merge: repeatedly take the first head that does not appear in the tail of any list.
```

```python
class O: pass
class A(O): pass
class B(O): pass
class C(O): pass
class D(O): pass
class E(O): pass
class K1(A, B, C): pass
class K2(D, B, E): pass
class K3(D, A): pass
class Z(K1, K2, K3): pass

[c.__name__ for c in Z.__mro__]
# ['Z', 'K1', 'K2', 'K3', 'D', 'A', 'B', 'C', 'E', 'O', 'object']
```

```mermaid
flowchart BT
    A --> O
    B --> O
    C --> O
    D --> O
    E --> O
    K1 --> A
    K1 --> B
    K1 --> C
    K2 --> D
    K2 --> B
    K2 --> E
    K3 --> D
    K3 --> A
    Z --> K1
    Z --> K2
    Z --> K3
```

If no consistent order exists, class creation fails with `TypeError: Cannot create a consistent method resolution order (MRO) for bases ...`.

`super()` returns a proxy that continues the search **after the current class in the MRO of the instance's type**. Zero-argument `super()` works because the compiler gives each method that uses it a hidden `__class__` cell. This makes cooperative mixins possible, provided every class calls `super()` and accepts `**kwargs`:

```python
class Base:
    def __init__(self, **kwargs: object) -> None:
        super().__init__(**kwargs)


class Timestamped(Base):
    def __init__(self, *, created: str = "now", **kwargs: object) -> None:
        self.created = created
        super().__init__(**kwargs)


class Tagged(Base):
    def __init__(self, *, tags: tuple[str, ...] = (), **kwargs: object) -> None:
        self.tags = tags
        super().__init__(**kwargs)


class Note(Timestamped, Tagged):
    pass


n = Note(created="2026-11-03", tags=("draft",))
[c.__name__ for c in Note.__mro__]   # ['Note', 'Timestamped', 'Tagged', 'Base', 'object']
```

The starter's errors use multiple inheritance in its simplest safe form: `BookNotFoundError(CatalogError, KeyError)` has MRO `BookNotFoundError, CatalogError, KeyError, LookupError, Exception, ...`, so it can be caught as either. Prefer composition (`Catalog` *has* a repository) over deep inheritance trees; inherit to share an interface, compose to share behaviour.

### 3.5 Dataclasses, Enums and Immutable Records

`@dataclass` generates `__init__`, `__repr__` and `__eq__` (and optionally ordering, hashing and `__slots__`) from annotated class attributes. The starter's `Book` is a frozen, slotted, keyword-only dataclass that normalises its own fields:

```python
from dataclasses import dataclass, field, replace
from decimal import Decimal
from enum import StrEnum
from typing import Self


class Status(StrEnum):
    WANT = "want"
    READING = "reading"
    DONE = "done"


@dataclass(frozen=True, slots=True, kw_only=True)
class Book:
    isbn: str
    title: str
    author: str
    pages: int
    price: Decimal = Decimal("0.00")
    status: Status = Status.WANT
    tags: frozenset[str] = field(default_factory=frozenset)

    def __post_init__(self) -> None:
        object.__setattr__(self, "isbn", normalize_isbn(self.isbn))
        object.__setattr__(self, "price", parse_price(self.price))
        object.__setattr__(self, "tags", frozenset(t.lower() for t in self.tags))
        object.__setattr__(self, "status", Status(self.status))
        if not self.title.strip():
            raise ValueError("title must not be empty")
        if self.pages <= 0:
            raise ValueError("pages must be positive")

    def with_status(self, status: Status | str) -> Self:
        return replace(self, status=Status(status))
```

| Line / API | Role | What happens at runtime |
| :--- | :--- | :--- |
| `frozen=True` | Immutability | Generated `__setattr__` raises `FrozenInstanceError`; a `__hash__` based on all fields is generated, so books can live in sets. |
| `slots=True` | Memory, typo safety | The decorator builds a new class with `__slots__`, so there is no per-instance `__dict__` and `book.titel = "x"` is impossible. |
| `kw_only=True` | Safe construction | `Book("978...", "Title", ...)` raises `TypeError`; every field must be named. |
| `field(default_factory=frozenset)` | Per-instance defaults | The factory runs for each instance; a bare mutable default such as `[]` is rejected with `ValueError: mutable default`. |
| `__post_init__` | Validation and normalisation | Runs after the generated `__init__`. |
| `object.__setattr__(self, ...)` | Write inside a frozen class | Bypasses the frozen `__setattr__`; only acceptable inside `__post_init__`. |
| `replace(self, status=...)` | Copy with changes | Calls `__init__` again, so `__post_init__` validation runs on the copy too. |
| `Status(StrEnum)` | Closed set of values | `Status("done") is Status.DONE`; `Status.DONE == "done"` is `True`, which keeps JSON and query strings simple. `Status("lost")` raises `ValueError`. |

Ways to define a record in Python:

| Tool | Mutable | Validation | Speed / memory | Best for |
| --- | --- | --- | --- | --- |
| `tuple` / `namedtuple` | No | None | Smallest, fastest | Return values, CSV rows |
| `typing.NamedTuple` | No | None | Same as namedtuple, with hints | Typed tuples |
| `@dataclass` | Your choice | `__post_init__` only | Small with `slots=True` | Internal domain objects (`Book`) |
| `TypedDict` | Yes (it is a dict) | None, static only | dict | Typing JSON you pass through |
| `attrs` | Your choice | Validators, converters | Similar to dataclass | Richer dataclass needs |
| Pydantic `BaseModel` | Your choice | Full parsing and coercion | Heavier, fast Rust core | Untrusted input at boundaries (`BookIn` in `main.py`) |

The starter uses both deliberately: `BookIn` (Pydantic) parses untrusted HTTP JSON, then builds a `Book` (dataclass) that the rest of the code trusts.

Other enum flavours: `Enum` (values of any type), `IntEnum` (compares with ints), `Flag` (bitwise combinations such as `Permission.READ | Permission.WRITE`), and `auto()` to generate values.

### 3.6 Abstract Base Classes, Protocols and Generics

Python supports two kinds of subtyping. **Nominal**: a class is a subtype because it inherits (`class FileStore(Store)`); `abc.ABC` plus `@abstractmethod` makes instantiation fail until every abstract method is implemented. **Structural**: a class is a subtype because it has the right methods; `typing.Protocol` describes the shape and type checkers verify it, with no inheritance needed.

```python
from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable


class Store(ABC):
    @abstractmethod
    def save(self, key: str, data: bytes) -> None: ...


class Broken(Store):
    pass

Broken()   # TypeError: Can't instantiate abstract class Broken without an implementation for abstract method 'save'


@runtime_checkable
class Renderable(Protocol):
    def render(self) -> str: ...


class Badge:                       # no base class at all
    def render(self) -> str:
        return "<span>new</span>"

isinstance(Badge(), Renderable)    # True: runtime_checkable checks method names only
```

The starter's repository is a generic protocol written with PEP 695 syntax (3.12+), which declares type parameters in brackets instead of with `TypeVar`:

```python
from collections.abc import Iterator
from typing import Protocol


class Repository[K, V](Protocol):
    def get(self, key: K) -> V | None: ...
    def put(self, key: K, value: V) -> None: ...
    def delete(self, key: K) -> bool: ...
    def __iter__(self) -> Iterator[V]: ...
    def __len__(self) -> int: ...


class InMemoryRepository[K, V]:
    def __init__(self) -> None:
        self._items: dict[K, V] = {}

    def get(self, key: K) -> V | None:
        return self._items.get(key)

    def put(self, key: K, value: V) -> None:
        self._items[key] = value

    def delete(self, key: K) -> bool:
        return self._items.pop(key, None) is not None

    def __iter__(self) -> Iterator[V]:
        return iter(list(self._items.values()))

    def __len__(self) -> int:
        return len(self._items)


repo: Repository[str, int] = InMemoryRepository[str, int]()   # checker verifies the shape
InMemoryRepository.__type_params__    # (K, V): introspectable at runtime
```

**Variance** says whether `Box[Dog]` may be used where `Box[Animal]` is expected.

| Variance | Rule | Typical shape | Example |
| --- | --- | --- | --- |
| Covariant | `Box[Dog]` is a `Box[Animal]` | read-only producers | `Sequence[T]`, `Iterator[T]`, return types |
| Contravariant | `Sink[Animal]` is a `Sink[Dog]` | write-only consumers | `Callable[[T], None]` parameters |
| Invariant | neither | read and write | `list[T]`, `dict[K, V]` |

With PEP 695 syntax the checker **infers** variance from how the parameter is used. The pre-3.12 spelling makes it explicit:

```python
from typing import Generic, TypeVar

T_co = TypeVar("T_co", covariant=True)
T_contra = TypeVar("T_contra", contravariant=True)


class Source(Generic[T_co]):
    def read(self) -> T_co: ...


class Sink(Generic[T_contra]):
    def write(self, item: T_contra) -> None: ...
```

Why `list` must be invariant: if `list[Dog]` were a `list[Animal]`, a function could append a `Cat` to your list of dogs.

| Choose | When |
| --- | --- |
| `Protocol` | You consume objects you do not control (duck typing with checking); the starter's `Repository`. |
| `ABC` | You own a hierarchy and want instantiation to fail loudly if a method is missing; you need shared concrete helpers. |
| Plain base class | Shared implementation, no enforcement needed. |

### 3.7 Class Creation: Metaclasses and `__init_subclass__`

Classes are objects too, created by a **metaclass**; the default is `type`. `type(name, bases, namespace)` builds a class directly.

```mermaid
sequenceDiagram
    participant Src as class JSONHandler(Base)
    participant Meta as metaclass (type)
    participant Ns as namespace dict
    participant Base as Base.__init_subclass__
    Src->>Meta: __prepare__(name, bases)
    Meta-->>Ns: empty dict
    Src->>Ns: execute class body (defs, attributes)
    Src->>Meta: __new__(mcs, name, bases, ns)
    Meta->>Meta: call __set_name__ on descriptors
    Meta->>Base: __init_subclass__(cls, **kwargs)
    Meta-->>Src: class object bound to JSONHandler
```

A metaclass can intercept every step, for example to register subclasses:

```python
class AutoRegistry(type):
    registry: dict[str, type] = {}

    def __new__(mcs, name, bases, namespace, **kwargs):
        cls = super().__new__(mcs, name, bases, namespace, **kwargs)
        if bases:                         # skip the root class itself
            mcs.registry[name] = cls
        return cls


class Handler(metaclass=AutoRegistry): pass
class JSONHandler(Handler): pass
class XMLHandler(Handler): pass

AutoRegistry.registry   # {'JSONHandler': <class 'JSONHandler'>, 'XMLHandler': <class 'XMLHandler'>}
```

Since 3.6, `__init_subclass__` covers most of these needs without a metaclass, and without metaclass conflicts when two libraries each want their own:

```python
class Model:
    tables: dict[str, type] = {}

    def __init_subclass__(cls, *, table: str | None = None, **kwargs: object) -> None:
        super().__init_subclass__(**kwargs)       # stay cooperative
        cls.table = table or cls.__name__.lower()
        Model.tables[cls.table] = cls


class User(Model, table="auth_users"): pass
class Order(Model): pass

Model.tables    # {'auth_users': <class 'User'>, 'order': <class 'Order'>}
```

| Hook | Runs | Use for |
| --- | --- | --- |
| Class decorator | after the class exists | adding methods, registering (`@dataclass` is one) |
| `__init_subclass__` | when a subclass is created | registries, validating subclass definitions, per-subclass config |
| `__set_name__` | for each descriptor at class creation | descriptors that need their attribute name |
| Metaclass | every step, including `__prepare__` and `__call__` | ORMs and frameworks that must control instance creation or the namespace |

Rule of thumb: reach for a class decorator, then `__init_subclass__`, and only then a metaclass. The lab's `src/runtime/metaprogramming.py` shows both `RegistryMeta` and `SubclassRegistryBase` side by side.

### 3.8 The Memory Model: References, Reference Counting and the Cycle Collector

Every CPython object starts with a header holding a **reference count** and a pointer to its **type**. On a 64-bit build that header is 16 bytes, which is why `sys.getsizeof(object())` is 16. Variable-size objects (lists, tuples, ints) add a size field.

```text
  PyObject (fixed size)                 PyVarObject (list, tuple, int ...)
  +---------------+---------------+     +---------------+---------------+---------------+
  | ob_refcnt  8B | ob_type    8B |     | ob_refcnt  8B | ob_type    8B | ob_size    8B |
  +---------------+---------------+     +---------------+---------------+---------------+
  | type-specific fields ...      |     | items or digits ...                           |
  +-------------------------------+     +-----------------------------------------------+
```

Sizes measured on CPython 3.14, 64-bit Linux (they change between versions, so measure on yours):

```python
import sys

sys.getsizeof(object())   # 16
sys.getsizeof(0)          # 28  int header plus one 30-bit digit
sys.getsizeof(2**30)      # 32  a second digit
sys.getsizeof(1.0)        # 24
sys.getsizeof("")         # 41  compact ASCII string
sys.getsizeof([])         # 56
sys.getsizeof(())         # 48 (it was 40 on 3.13): exact sizes are not a stable API
sys.getsizeof({})         # 64
```

`getsizeof` is shallow: a list's size counts its pointer array, not the objects it points to. The lab's `calculate_deep_size` in `src/internals/memory_model.py` walks references to estimate the full footprint.

**Reference counting** is CPython's primary mechanism. Binding a name, storing in a container or passing an argument increments the count; unbinding decrements it; when it hits zero the object is freed **immediately**, which is why files opened without `with` usually close promptly on CPython (but not on PyPy, so do not rely on it).

```python
import sys

data = [1, 2, 3]
sys.getrefcount(data)   # 2: the name, plus the temporary argument reference
alias = data
sys.getrefcount(data)   # 3
del alias
sys.getrefcount(data)   # 2
```

Since 3.12, some objects are **immortal** (PEP 683): `None`, `True`, small ints and interned strings have a fixed reference count that is never decremented, which avoids cache-line writes and makes them safe to share between threads and interpreters. Their `getrefcount` result is a large constant.

**Cycles** defeat reference counting: two objects that point at each other keep each other's count above zero after the last outside reference disappears.

```mermaid
flowchart LR
    ROOT["name 'a' (deleted)"] -.-> A["Node A refcount 1"]
    A -->|".next"| B["Node B refcount 1"]
    B -->|".prev"| A
    GC["cycle collector"] -->|"subtracts internal references: both reach 0"| FREE["unreachable: free A and B"]
```

The **cycle collector** (`Modules/gcmodule.c`, the `gc` module) tracks container objects only (lists, dicts, instances, not ints or strings). For a set of tracked objects it copies each refcount into `gc_refs`, subtracts one for every reference coming from *inside* the set (via `tp_traverse`), and anything left at zero with nothing reachable from an object with external references is garbage. It is generational: new objects start in generation 0, collected most often, and survivors are promoted. On 3.14 `gc.get_threshold()` returns `(2000, 10, 10)`. (3.14.0-3.14.4 briefly shipped an incremental two-generation collector, which was reverted in 3.14.5 because of memory growth reports.)

```python
import gc


class Node:
    def __init__(self) -> None:
        self.other: "Node | None" = None


a, b = Node(), Node()
a.other, b.other = b, a     # a cycle
del a, b                    # refcounts stay at 1: nothing is freed yet
gc.collect()                # returns the number of unreachable objects found, here 2 or more
```

**`__slots__`** replaces the per-instance `__dict__` with fixed slots. Modern CPython already stores instance attributes inline until you touch `__dict__`, so the saving is smaller than older guides claim, but slots still prevent typos and the dict materialisation cost:

```python
import sys


class Regular:
    def __init__(self, x: float, y: float) -> None:
        self.x, self.y = x, y


class Slotted:
    __slots__ = ("x", "y")

    def __init__(self, x: float, y: float) -> None:
        self.x, self.y = x, y


r, s = Regular(1.0, 2.0), Slotted(1.0, 2.0)
sys.getsizeof(r), sys.getsizeof(s)   # (48, 48) on 3.14: attributes are inline either way
sys.getsizeof(r.__dict__)            # 296: asking for __dict__ builds a real dict
s.z = 3                              # AttributeError: ... and no __dict__ for setting new attributes
```

Slots cost flexibility: no new attributes, no `__weakref__` unless listed, and every class in a hierarchy needs its own `__slots__` for the benefit to hold.

**Weak references** point at an object without keeping it alive, which suits caches and observer lists:

```python
import weakref


class Cover:
    def __init__(self, isbn: str) -> None:
        self.isbn = isbn


cover = Cover("9780306406157")
ref = weakref.ref(cover)
ref().isbn          # '9780306406157'
del cover
ref()               # None: the object was freed

cache: weakref.WeakValueDictionary[str, Cover] = weakref.WeakValueDictionary()
```

The pymalloc allocator that hands out the memory for small objects is covered in [M2](#m2-masterclass-cpython-memory-allocator-pymalloc).

### 3.9 Exceptions: Hierarchies, Chaining, Notes and Groups

```mermaid
flowchart TD
    BE["BaseException"] --> SE["SystemExit"]
    BE --> KI["KeyboardInterrupt"]
    BE --> GE["GeneratorExit"]
    BE --> EX["Exception"]
    BE --> BEG["BaseExceptionGroup"]
    EX --> VE["ValueError"]
    EX --> LE["LookupError"]
    LE --> KE["KeyError"]
    EX --> OSE["OSError"]
    OSE --> FNF["FileNotFoundError"]
    EX --> CE["CatalogError (app/errors.py)"]
    CE --> IIE["InvalidIsbnError (also ValueError)"]
    CE --> BNF["BookNotFoundError (also KeyError)"]
    CE --> DBE["DuplicateBookError"]
```

The full statement has four clauses, each with a job:

```python
def load_shelf(path: str) -> list[str]:
    fh = None
    try:
        fh = open(path, encoding="utf-8")       # only the code that can fail
    except FileNotFoundError:
        return []                               # handle a specific, expected failure
    except PermissionError as exc:
        raise CatalogError(f"cannot read {path}") from exc   # translate, keep the cause
    else:
        return fh.read().splitlines()           # runs only if try raised nothing
    finally:
        if fh is not None:
            fh.close()                          # always runs, even after return
```

`else` keeps the success path out of `try`, so an exception raised there is not accidentally swallowed by the `except` clauses. `finally` runs on success, on exception and on `return`; since 3.14 a `return`, `break` or `continue` inside `finally` is a `SyntaxWarning` (PEP 765) because it silently discards the in-flight exception.

The starter's domain errors inherit from both a common base and the built-in that describes them:

```python
class CatalogError(Exception):
    """Base class for every error the catalog raises on purpose."""


class InvalidIsbnError(CatalogError, ValueError):
    def __init__(self, raw: str, reason: str) -> None:
        super().__init__(f"invalid ISBN {raw!r}: {reason}")
        self.raw = raw
        self.reason = reason


class BookNotFoundError(CatalogError, KeyError):
    def __init__(self, isbn: str) -> None:
        super().__init__(isbn)
        self.isbn = isbn

    def __str__(self) -> str:
        return f"no book with ISBN {self.isbn}"
```

The FastAPI layer catches the base class once and maps subclasses to HTTP status codes (`404`, `409`, `422`), so new domain errors only need a new branch there.

**Chaining** links a low-level cause to a high-level error. `raise New(...) from exc` sets `__cause__` and the traceback prints both, joined by "The above exception was the direct cause of the following exception". Raising inside an `except` block without `from` sets `__context__` ("During handling of the above exception, another exception occurred"). `raise New(...) from None` hides the context when it is noise.

**Notes** (3.11+) add context without wrapping:

```python
def import_row(raw: str) -> int:
    try:
        return int(raw)
    except ValueError as low:
        err = CatalogError("import failed")
        err.add_note("row 7 of books.csv")      # printed under the traceback
        raise err from low
```

**Exception groups** (PEP 654, 3.11+) carry several unrelated failures at once, which is what `asyncio.TaskGroup` raises when more than one task fails. `except*` handles each matching subset and lets the rest propagate:

```python
def validate_all(rows: list[str]) -> None:
    errors: list[Exception] = []
    for i, row in enumerate(rows, 1):
        try:
            normalize_isbn(row)
        except InvalidIsbnError as exc:
            exc.add_note(f"row {i}")
            errors.append(exc)
    if errors:
        raise ExceptionGroup("invalid rows", errors)


try:
    validate_all(["9780306406157", "123", "978-0-306-40615-8"])
except* InvalidIsbnError as group:
    for exc in group.exceptions:
        print(exc, exc.__notes__)
```

Since 3.14 (PEP 758), several exception types may be listed without parentheses when there is no `as`: `except TimeoutError, ConnectionError:`.

| Do | Don't |
| --- | --- |
| Catch the narrowest type you can handle | `except Exception: pass` |
| Let unexpected errors propagate to one top-level handler that logs | Log and re-raise at every layer, producing the same traceback five times |
| Translate at boundaries with `raise ... from exc` | Lose the original traceback by raising a new error without `from` |
| Use `else` for the success path | Put ten lines in `try` when one can fail |
| Inherit from `Exception` | Inherit from `BaseException` (it bypasses `except Exception`) |

### 3.10 Context Managers and Resource Cleanup

`with` guarantees cleanup. `with mgr as x:` calls `mgr.__enter__()` and binds its result to `x`, runs the block, then always calls `mgr.__exit__(exc_type, exc, tb)`. If `__exit__` returns a true value the exception is suppressed; otherwise it propagates.

```mermaid
sequenceDiagram
    participant Code as with shelf.transaction()
    participant CM as generator-based context manager
    participant Repo as repository
    Code->>CM: __enter__()
    CM->>Repo: snapshot()
    CM-->>Code: yield self
    Code->>Repo: remove(...) then raise RuntimeError
    Code->>CM: __exit__(RuntimeError, ...)
    CM->>Repo: restore(saved)
    CM-->>Code: re-raise RuntimeError
```

The starter's transaction is written with `contextlib.contextmanager`: code before `yield` is `__enter__`, code after it (or in `except`/`finally`) is `__exit__`.

```python
from contextlib import contextmanager


@contextmanager
def transaction(self) -> Iterator["Catalog"]:
    saved = self._repo.snapshot()
    try:
        yield self
    except BaseException:
        self._repo.restore(saved)
        raise
```

| Line / API | Role | What happens at runtime |
| :--- | :--- | :--- |
| `@contextmanager` | Turn a generator into a context manager | Returns an object whose `__enter__` runs the generator to the `yield`. |
| `saved = ...snapshot()` | Setup | Shallow copy of the storage dict; books are immutable, so sharing them is safe. |
| `yield self` | Hand control to the block | The value after `yield` is what `as` binds. |
| `except BaseException` | Roll back on anything | Includes `KeyboardInterrupt`; a half-applied import is never left behind. |
| `raise` | Do not swallow | The caller still sees the original exception and traceback. |

A class-based manager is better when you need state or reuse:

```python
import time


class Timer:
    def __enter__(self) -> "Timer":
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.elapsed = time.perf_counter() - self.start
        return False             # never suppress exceptions


with Timer() as t:
    sum(range(1_000_000))
print(f"{t.elapsed:.4f}s")
```

`contextlib` has more: `suppress(FileNotFoundError)` for an expected, ignorable error; `closing(obj)` for objects with only `close()`; `chdir(path)` (3.11+); and `ExitStack` for a number of resources known only at runtime.

```python
from contextlib import ExitStack


def merge_files(paths: list[str], out_path: str) -> None:
    with ExitStack() as stack:
        sources = [stack.enter_context(open(p, encoding="utf-8")) for p in paths]
        out = stack.enter_context(open(out_path, "w", encoding="utf-8"))
        for src in sources:
            out.writelines(src)
    # every file is closed here, in reverse order, even if one open() failed halfway
```

`AsyncExitStack` and `@asynccontextmanager` are the async equivalents; the FastAPI `lifespan` function in [`app/main.py`](app/main.py) is an `@asynccontextmanager` that sets up the catalog before the server accepts requests.

### 3.11 Pitfalls

| Pitfall | Symptom | Fix |
| --- | --- | --- |
| Mutable class attribute used as per-instance state (`items = []` in the class body) | All instances share one list | Create it in `__init__`, or `field(default_factory=list)`. |
| Defining `__eq__` without `__hash__` | `TypeError: unhashable type: 'Version'` when used in a set | Add `__hash__` from the same fields, or make it a frozen dataclass. |
| Mutating an object that is a dict key | Lookups miss an entry that is visibly there | Only use immutable values as keys. |
| Returning `False` instead of `NotImplemented` from `__eq__`/`__lt__` | `a == b` and `b == a` disagree; mixed-type sorts break | Return `NotImplemented`. |
| Descriptor storing the value on itself | Every instance shares the last assigned value | Store on the instance (`setattr(instance, private, value)`). |
| Forgetting `super().__init__()` in a cooperative hierarchy | `AttributeError` for attributes a mixin should have set | Call `super()` in every `__init__`, pass `**kwargs` through. |
| Inconsistent base order | `TypeError: Cannot create a consistent method resolution order (MRO)` | Reorder bases so subclasses come before their parents. |
| Bare mutable dataclass default | `ValueError: mutable default <class 'list'> for field tags is not allowed: use default_factory` | `field(default_factory=list)`. |
| `except Exception: pass` | Bugs vanish; the program continues with corrupt state | Catch specific types; log unexpected ones and re-raise. |
| `return` inside `finally` | The real exception disappears; `SyntaxWarning` on 3.14+ | Move the `return` after the `try` statement. |
| Relying on `__del__` for cleanup | Files or sockets stay open under PyPy, during cycles, or at shutdown | Use `with` and context managers. |
| Reference cycles through closures, tracebacks or caches | Memory grows until the GC runs, or forever if a global cache holds them | `weakref`, clear caches, `del exc` after storing a traceback. |
| Assuming `sys.getsizeof` is the full cost | Memory estimates off by 10x for nested data | Measure with `tracemalloc` (Stage 6) or a deep-size walk. |

### 3.12 Best Practices

- **Model domain values as frozen, slotted dataclasses**: immutability removes a whole class of aliasing bugs and makes objects safe dict keys.
- **Validate at construction (`__post_init__`) so invalid objects cannot exist**: every later function can trust its inputs.
- **Use Pydantic (or similar) only at the edges**: parse untrusted input once, then hand plain dataclasses to the core.
- **Prefer composition and protocols to inheritance**: `Catalog` depends on a repository shape, not a base class, so tests can pass any implementation.
- **Give each library one exception base class that also inherits the closest built-in**: callers can catch everything from you, or keep using `except KeyError`.
- **Chain with `raise ... from exc` at layer boundaries**: the root cause stays in the traceback.
- **Wrap every acquire/release pair in `with`**: files, locks, transactions and network connections clean up on every path.
- **Reach for decorators and `__init_subclass__` before metaclasses**: same power for most needs, no metaclass conflicts.
- **Implement `__repr__` on every class you debug**: an unambiguous repr shortens every investigation.
- **Measure memory before optimising it**: modern CPython's inline attribute storage already removes much of the old `__dict__` cost.

### 3.13 Hands-on Exercise

Add a `Loan` record and a `LoanBook` service to the starter:

1. In [`app/models.py`](app/models.py), create `@dataclass(frozen=True, slots=True, kw_only=True) class Loan` with `isbn: str`, `borrower: str`, `due: datetime.date`, and a property `overdue(self, today: date) -> bool` (make it a method, since it needs an argument). Validate in `__post_init__` that `borrower` is not blank.
2. In [`app/errors.py`](app/errors.py), add `AlreadyLoanedError(CatalogError)`.
3. In a new `app/loans.py`, write `class LoanBook` holding a `Catalog` (composition) and an `InMemoryRepository[str, Loan]`. Methods: `lend(isbn, borrower, days=14, *, today)` (raises `BookNotFoundError` via the catalog, `AlreadyLoanedError` if lent, and sets the book's status to `READING`), `give_back(isbn)`, and `overdue(today) -> list[Loan]` sorted by due date.
4. Make `LoanBook.lend_many(requests)` all-or-nothing using an `ExitStack` that enters both `catalog.transaction()` and a rollback of the loan repository.

Expected behaviour:

```python
>>> from datetime import date
>>> loans = LoanBook(seed())
>>> loans.lend("9781491946008", "sam", today=date(2026, 11, 1))
Loan(isbn='9781491946008', borrower='sam', due=datetime.date(2026, 11, 15))
>>> loans.lend("9781491946008", "kim", today=date(2026, 11, 1))
Traceback (most recent call last):
  ...
app.errors.AlreadyLoanedError: 9781491946008 is already on loan to sam
>>> [l.isbn for l in loans.overdue(date(2026, 12, 1))]
['9781491946008']
```

Add `tests/test_stage3_loans.py` and cover the error paths, the rollback, and that `Loan` is hashable and immutable. The existing `tests/test_stage3_models.py` shows how to assert on frozen and slotted dataclasses.

[Back to top ⤴️](#-table-of-contents)

---

## 4. Stage 4: Concurrency, Asyncio & the GIL

How CPython runs more than one thing at a time: the global interpreter lock, the free-threaded build, the three concurrency models in the standard library, and structured concurrency with `asyncio`. Prerequisite: Stages 1-3, especially generators (2.8) and exceptions (3.9).

### 4.1 The Global Interpreter Lock (GIL)

The GIL is a mutex in the default CPython build (`Python/ceval_gil.c`) that allows only **one thread to execute Python bytecode at a time** in a given interpreter.

**Why it exists.**

1. **Cheap, safe reference counting.** Every object's `ob_refcnt` changes constantly. Without a lock, concurrent increments and decrements from two threads would race and corrupt memory; making every update atomic would slow single-threaded code.
2. **Simple C extensions.** Decades of extension modules assume that while they hold the GIL, no other Python code touches their state.

**When it is released.**

- **Blocking I/O**: socket reads and writes, file I/O, `time.sleep()`, `select`, subprocess waits. This is why threads speed up I/O-bound programs even with the GIL.
- **Long C computations** that opt in with `Py_BEGIN_ALLOW_THREADS`: NumPy array operations, `hashlib` on large buffers, `zlib`/`zstd` compression, many image libraries.
- **On a timer**: a running thread is asked to drop the GIL after the switch interval, `sys.getswitchinterval()`, which defaults to 0.005 s (5 ms). The old bytecode-count "check interval" (`sys.setcheckinterval`) was removed in 3.9.

The consequence: pure-Python CPU-bound work does not get faster with threads on the default build. Use processes, C extensions, or the free-threaded build.

### 4.2 Free-Threaded CPython (PEP 703, PEP 779)

The free-threaded build removes the GIL. It was experimental in 3.13 and has been **officially supported** since 3.14 (PEP 779), shipped as a separate interpreter (`python3.14t`, `python3.15t`) next to the default one. It is still optional: the default build keeps the GIL.

How it stays memory-safe without a global lock:

- **Biased reference counting**: the thread that owns an object updates its count without atomics; other threads use atomic operations on a separate shared counter.
- **Immortal and deferred objects**: immortal objects (PEP 683) never change their count, and some objects (functions, code, modules) use deferred counting to avoid contention.
- **mimalloc**: a thread-aware allocator replaces pymalloc, and lets the GC find objects without a global list.
- **Per-object locks**: built-in containers (`list`, `dict`, `set`) take lightweight per-object critical sections, so individual operations stay atomic as they were under the GIL.

Costs: single-threaded code runs roughly 5-10% slower than on the default build in 3.14, and C extensions must be built for the `t` ABI and declare that they are thread-safe, or the interpreter re-enables the GIL when it imports them. Check with `sys._is_gil_enabled()`.

### 4.3 Concurrency Matrix: Threading vs Multiprocessing vs Asyncio

| Dimension | `threading` | `multiprocessing` | `asyncio` |
| :--- | :--- | :--- | :--- |
| **Model** | Pre-emptive OS threads | Separate processes, shared nothing | Cooperative coroutines on one thread |
| **GIL** | Serialises bytecode (default build); parallel on the free-threaded build | Each process has its own interpreter and GIL | One thread, so the GIL is irrelevant |
| **Switching** | OS scheduler, at any bytecode boundary | OS process switch | Only at `await` |
| **Memory per unit** | An OS thread with its own stack (megabytes reserved, less committed) | A whole interpreter process | A few KB per task |
| **Communication** | Shared memory plus locks | Pipes, queues, `shared_memory`; data is pickled | In-process queues and events |
| **Best for** | Blocking I/O with synchronous libraries | CPU-heavy pure Python work | Very many concurrent network connections |

Since 3.14 there is a fourth option, `concurrent.interpreters` and `InterpreterPoolExecutor` (PEP 734): several isolated interpreters in one process, each with its own GIL, cheaper than processes but with limited object sharing.

### 4.4 Asyncio Architecture: Event Loop, Coroutines and TaskGroups

`asyncio` runs coroutines on an event loop that multiplexes I/O with the operating system's readiness API (`epoll` on Linux, `kqueue` on macOS, IOCP on Windows).

```mermaid
flowchart TD
    Loop["asyncio event loop"] --> ReadyQueue["ready queue of callbacks and task steps"]
    Loop --> Selectors["I/O multiplexer: epoll / kqueue / IOCP"]
    Loop --> Timers["timer heap: asyncio.sleep, call_later"]
    ReadyQueue -->|step a task| Coro["coroutine runs until its next await"]
    Coro -->|waits on I/O| Selectors
    Coro -->|waits on time| Timers
    Selectors -->|fd ready| ReadyQueue
    Timers -->|deadline reached| ReadyQueue
```

**Structured concurrency with `asyncio.TaskGroup` (3.11+).** All child tasks finish before the `async with` block exits; if one fails, the others are cancelled and the failures are raised together.

```python
import asyncio


async def fetch_user(user_id: int) -> dict[str, object]:
    await asyncio.sleep(0.05)
    return {"id": user_id, "name": f"User-{user_id}"}


async def fetch_orders(user_id: int) -> list[dict[str, object]]:
    await asyncio.sleep(0.05)
    return [{"order_id": 101, "total": 99.50}]


async def main() -> None:
    async with asyncio.TaskGroup() as tg:
        user = tg.create_task(fetch_user(1))
        orders = tg.create_task(fetch_orders(1))
    # Both have finished here (about 0.05 s in total, not 0.1 s).
    print(user.result(), orders.result())


asyncio.run(main())
```

The lab's `src/runtime/event_loop.py` contains `MicroEventLoop`, a tiny generator-driven scheduler that shows the same ready-queue idea without `asyncio`.

### 4.5 Exception Groups in Concurrent Code

When several tasks in a `TaskGroup` fail, they raise an `ExceptionGroup`, and `except*` handles each kind separately (see 3.9 for the mechanics):

```python
import asyncio


async def fail_network() -> None:
    raise ConnectionError("upstream reset")


async def fail_database() -> None:
    raise TimeoutError("query took too long")


async def main() -> None:
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(fail_network())
            tg.create_task(fail_database())
    except* ConnectionError as eg:
        print(f"network failures: {eg.exceptions}")
    except* TimeoutError as eg:
        print(f"timeouts: {eg.exceptions}")


asyncio.run(main())
```

[Back to top ⤴️](#-table-of-contents)

---

## 5. Stage 5: I/O, HTTP, Validation & Testing

Files and paths, validating untrusted data with Pydantic, how ASGI services are deployed, and testing with pytest. Prerequisite: Stages 1-4.

### 5.1 Files and Paths with `pathlib`

`pathlib.Path` replaces string juggling with `os.path` by an object with methods and the `/` operator:

```python
from pathlib import Path

data_dir = Path.cwd() / "scratch" / "data"
data_dir.mkdir(parents=True, exist_ok=True)

log_file = data_dir / "app.log"
log_file.write_text("2026-11-03 INFO system operational\n", encoding="utf-8")
print(log_file.read_text(encoding="utf-8").strip())

print(log_file.exists(), log_file.stat().st_size)   # True 35
print(log_file.suffix, log_file.stem, log_file.parent.name)   # .log app data

for path in data_dir.glob("*.log"):
    print(path.name)

log_file.unlink()
data_dir.rmdir()
data_dir.parent.rmdir()
```

### 5.2 Runtime Validation with Pydantic v2

Pydantic validates and converts data according to type hints. Version 2 moved the validation engine into `pydantic-core`, written in Rust, which made it many times faster than v1 and lets it parse JSON straight into models with `Model.model_validate_json(raw)`.

```python
from pydantic import BaseModel, ConfigDict, EmailStr, Field   # EmailStr needs: pip install "pydantic[email]"


class UserProfile(BaseModel):
    model_config = ConfigDict(frozen=True, str_strip_whitespace=True)

    id: int = Field(gt=0)
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    is_active: bool = True


UserProfile.model_validate_json('{"id": 7, "username": "  ada  ", "email": "ada@example.com"}')
# UserProfile(id=7, username='ada', email='ada@example.com', is_active=True)
```

The starter's `BookIn` model in [`app/main.py`](app/main.py) uses the same `Field` constraints for request bodies; FastAPI turns validation failures into `422` responses automatically.

### 5.3 High-Throughput ASGI Architectures

Python web services are deployed on ASGI (Asynchronous Server Gateway Interface) servers such as uvicorn, which can use `uvloop` (a libuv-based event loop) and `httptools` for parsing:

```text
+-------------------------------------------------------+
| Reverse proxy / load balancer (TLS, HTTP/2 and HTTP/3) |
+-------------------------------------------------------+
                           |
                 HTTP or Unix socket
                           v
+-------------------------------------------------------+
| uvicorn workers (ASGI server, uvloop event loop)      |
+-------------------------------------------------------+
                           |
                           v
+-------------------------------------------------------+
| FastAPI application (Starlette routing + Pydantic v2) |
| - connection pools (asyncpg, redis-py)                |
| - timeouts, backpressure, circuit breakers            |
+-------------------------------------------------------+
```

### 5.4 Testing with pytest

```bash
python -m pytest -q                                  # whole suite, offline
python -m pytest -q tests/test_stage2_catalog.py     # one file
python -m pytest -q -k "transaction"                 # tests whose name matches
python -m pytest --cov=app --cov=src --cov-report=term-missing
```

The starter's API tests build a fresh application per test through the factory, and enter `TestClient` as a context manager so the lifespan (catalog setup) runs:

```python
from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.catalog import seed
from app.main import create_app


@pytest.fixture
def client() -> Iterator[TestClient]:
    with TestClient(create_app(seed())) as c:
        yield c


def test_health(client: TestClient) -> None:
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"
```

[Back to top ⤴️](#-table-of-contents)

---

## 6. Stage 6: Performance, Profiling & Deployment

Finding where time and memory go, packaging the service as a container, and the CPython internals lab that ships with this repo. Prerequisite: Stages 1-5.

### 6.1 Profiling, Memory Leaks and Observability

1. **`cProfile` / `profiling.tracing`**: deterministic profilers that record every call. Exact call counts, noticeable overhead. `python -m cProfile -s tottime script.py`.
2. **`profiling.sampling` (3.15+)** and external samplers such as py-spy: inspect stacks many times per second with low overhead, and can attach to a running process.
3. **`tracemalloc`**: records where every allocation came from, down to file and line.

```python
import tracemalloc

tracemalloc.start()

payload = [str(i) * 10 for i in range(100_000)]   # the workload you suspect

snapshot = tracemalloc.take_snapshot()
for stat in snapshot.statistics("lineno")[:5]:
    print(stat)          # file:line: size=..., count=..., average=...
```

### 6.2 Docker Containerization

The repo's `Dockerfile` is multi-stage: a build stage installs the pinned requirements into a virtualenv, and a slim runtime stage copies only that virtualenv and the `app/` package, runs as an unprivileged user, and starts uvicorn through `python -m app`.

```bash
docker build -t learn-python .
docker run --rm -p 8000:8000 learn-python
curl localhost:8000/health
```

### 6.3 The CPython Internals Lab (`src/`)

The `src/` package is an interactive lab that accompanies the internals material in Stages 3-4 and the masterclasses.

```bash
python -m pip install -r requirements.txt -r requirements-dev.txt
uvicorn src.api.app:app --reload --port 8001      # development server for the lab only
```

Open `http://localhost:8001` for the dashboard:

- **Bytecode and AST disassembler**: disassembly, cyclomatic complexity and adaptive opcode analysis.
- **Memory and GC lab**: `PyObject` layout, reference counts and a live cyclic-garbage collection.
- **Concurrency and GIL benchmark**: single thread vs thread pool vs process pool.
- **Metaprogramming studio**: C3 MRO calculator and descriptor validation.
- **Micro event loop**: a tick-by-tick generator scheduler.

Command-line interface:

```bash
python -m src.cli dis "x = [i * 2 for i in range(10)]"   # disassemble a snippet
python -m src.cli gc                                     # GC thresholds and counts
python -m src.cli cycle                                  # build and collect a reference cycle
python -m src.cli benchmark                              # CPU-bound concurrency benchmark
```

REST API:

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Health check and interpreter version |
| `POST` | `/api/bytecode/disassemble` | Compile source; return instructions, AST complexity and constants |
| `GET` | `/api/memory/gc` | Generational GC thresholds, counts and tracked objects |
| `POST` | `/api/memory/cyclic-garbage` | Create and reclaim circular references |
| `GET` | `/api/concurrency/benchmark` | CPU and I/O workloads across thread and process pools |
| `POST` | `/api/runtime/eventloop-demo` | Cooperative multitasking simulation |
| `GET` | `/api/runtime/mro` | C3 linearisation of a diamond hierarchy |
| `POST` | `/api/sandbox/execute` | Run a snippet with captured stdout. **Disabled unless `LEARN_PYTHON_ENABLE_SANDBOX=1`**: `exec()` with a keyword blocklist is not a security boundary, so never expose it on a network. |

[Back to top ⤴️](#-table-of-contents)

---

## M1. Masterclass: CPython Compiler, Bytecode & the Adaptive Interpreter

What happens between `python app.py` and the first line of output, and how CPython 3.11+ rewrites its own bytecode while it runs.

### M1.1 The Compilation Pipeline

```mermaid
flowchart LR
    Source["source text"] --> Lexer["tokenizer (Parser/lexer)"]
    Lexer --> Parser["PEG parser (generated Parser/parser.c)"]
    Parser --> AST["AST (inspect with the ast module)"]
    AST --> SymTab["symbol table (Python/symtable.c)"]
    SymTab --> CFG["control-flow graph and optimiser (Python/flowgraph.c)"]
    CFG --> Code["code object, cached as .pyc"]
    Code --> VM["evaluation loop (Python/ceval.c)"]
```

1. **Tokenising** turns UTF-8 text into tokens: names, keywords, literals, operators, and `INDENT`/`DEDENT` for blocks.
2. **Parsing.** Since 3.9 CPython uses a PEG parser generated from `Grammar/python.gram`. It builds the AST directly and its unlimited lookahead made syntax such as parenthesised context managers and `match` possible.
3. **The symbol table** decides each name's scope before any bytecode exists: fast locals (`LOAD_FAST`), globals (`LOAD_GLOBAL`), and cell/free variables for closures (`LOAD_DEREF`). This is why an assignment anywhere in a function makes a name local everywhere in it (2.3).
4. **Code generation and optimisation** build basic blocks, fold constants (`2 * 60 * 60` becomes `7200`), remove dead code, thread jumps, and emit a code object with its constants, names and exception table.

```python
import ast

print(ast.dump(ast.parse("total = price * qty"), indent=2))
```

### M1.2 Frames and the Evaluation Loop

Each call runs in an interpreter frame (`_PyInterpreterFrame` since 3.11). Frames live in a per-thread contiguous stack rather than as separate heap objects; a full `PyFrameObject` is only created when something asks for it (a traceback, `sys._getframe()`, a debugger). A simplified view:

```text
+-------------------------------------------------------+
|                 _PyInterpreterFrame                   |
+-------------------------------------------------------+
| f_executable : the code object being run              |
| f_funcobj    : the function object                    |
| f_globals, f_builtins, f_locals                       |
| localsplus   : fast locals, cell/free vars, value stack|
| previous     : the caller's frame                     |
| instr_ptr    : next instruction to execute            |
+-------------------------------------------------------+
```

The loop in `Python/ceval.c` fetches the instruction at `instr_ptr`, decodes its 16-bit code unit (one byte opcode, one byte argument, with `EXTENDED_ARG` for larger arguments), and jumps to the handler. Since 3.12 the handlers are written once in `Python/bytecodes.c` and generated into C; with GCC and Clang, dispatch uses computed `goto`, and 3.14 adds an optional tail-calling interpreter (built with Clang 19+) that is a few percent faster again.

### M1.3 PEP 659: The Specialising Adaptive Interpreter

Before 3.11 every instruction was generic: `a + b` ran `BINARY_OP`, which looked up the types and their `__add__`/`__radd__` on every execution. PEP 659 made the interpreter rewrite hot instructions in place:

1. **Warm-up**: instructions start generic, with a small counter in an inline cache.
2. **Specialisation**: after a short warm-up, the interpreter looks at the actual operand types. If they are stable, the instruction is replaced: `BINARY_OP` becomes `BINARY_OP_ADD_INT`, `LOAD_GLOBAL` becomes `LOAD_GLOBAL_MODULE` or `LOAD_GLOBAL_BUILTIN`, `LOAD_ATTR` becomes `LOAD_ATTR_INSTANCE_VALUE`, `CALL` becomes `CALL_PY_EXACT_ARGS`.
3. **Inline caches**: extra `CACHE` code units after the instruction store type versions and dictionary key versions, so the specialised form can skip lookups.
4. **Deoptimisation**: a specialised instruction first checks its guards (for example "both operands are exact `int`"). If a guard fails it falls back to the generic path and, after repeated misses, de-specialises.

The same machinery feeds the tier-2 micro-op optimiser and the experimental copy-and-patch JIT (PEP 744), which ships in the official Windows and macOS binaries since 3.14 but is off by default.

### M1.4 Reading Bytecode with `dis`

Output from CPython 3.14 for this file (opcodes change between releases, so always check your version; the left column is the source line):

```python
import dis


def calculate_tax(gross: float, rate: float = 0.2) -> float:
    if gross <= 0:
        return 0.0
    return gross * rate


dis.dis(calculate_tax)
```

```text
  4           RESUME                   0

  5           LOAD_FAST_BORROW         0 (gross)
              LOAD_SMALL_INT           0
              COMPARE_OP              58 (bool(<=))
              POP_JUMP_IF_FALSE        3 (to L1)
              NOT_TAKEN

  6           LOAD_CONST               1 (0.0)
              RETURN_VALUE

  7   L1:     LOAD_FAST_BORROW_LOAD_FAST_BORROW 1 (gross, rate)
              BINARY_OP                5 (*)
              RETURN_VALUE
```

`LOAD_FAST_BORROW` (3.14) pushes a local without incrementing its reference count when the compiler can prove the frame keeps it alive; `LOAD_FAST_BORROW_LOAD_FAST_BORROW` is a superinstruction that loads two locals at once. After a function has run enough times, `dis.dis(f, adaptive=True)` shows the specialised forms:

```python
import dis


def add(a, b):
    return a + b

for _ in range(100):
    add(1, 2)

dis.dis(add, adaptive=True)
```

```text
  4           RESUME_CHECK             0

  5           LOAD_FAST_BORROW_LOAD_FAST_BORROW 1 (a, b)
              BINARY_OP_ADD_INT        0 (+)
              RETURN_VALUE
```

The lab exposes the same analysis at `POST /api/bytecode/disassemble` and through `python -m src.cli dis`.

[Back to top ⤴️](#-table-of-contents)

---

## M2. Masterclass: CPython Memory Allocator (pymalloc)

How CPython hands out memory for the millions of small, short-lived objects a program creates.

### M2.1 Arenas, Pools and Blocks

Calling the system `malloc` for every small object would be slow and fragment the heap, so CPython has its own allocator for requests of 512 bytes or less (`Objects/obmalloc.c`). Larger requests go straight to the system allocator.

```mermaid
flowchart TD
    OS["operating system (mmap / VirtualAlloc)"] -->|"1 MiB"| Arena["arena"]
    Arena --> Pool1["pool, 16 KiB: 16-byte blocks"]
    Arena --> Pool2["pool, 16 KiB: 32-byte blocks"]
    Arena --> PoolN["pool, 16 KiB: 512-byte blocks"]
    Pool1 --> Block1["block"]
    Pool1 --> Block2["block"]
    Pool1 --> BlockK["free block (linked into freeblock list)"]
```

1. **Size classes.** On current 64-bit builds requests are rounded up to a multiple of 16 bytes, giving 32 size classes from 16 to 512 bytes.
2. **Arenas** are large chunks mapped from the operating system: 1 MiB on current 64-bit builds (256 KiB before 3.10).
3. **Pools** are carved from arenas (16 KiB on current 64-bit builds, 4 KiB before 3.10). Each pool serves exactly one size class, so finding a block is pointer arithmetic, not a search.
4. **Blocks** are the slots handed to objects. Freed blocks go onto the pool's singly linked `freeblock` list, stored inside the free blocks themselves, so no extra bookkeeping memory is needed.
5. **Returning memory.** An arena is returned to the operating system only when every pool in it is empty. A long-running process that allocated a burst of objects can therefore keep a high resident size after freeing them, because a few survivors pin their arenas. Allocation order and object lifetimes matter more than `del`.

The free-threaded build replaces pymalloc with mimalloc. You can switch allocators for debugging with `PYTHONMALLOC=malloc` (use the system allocator, so tools like Valgrind see every allocation) or `PYTHONMALLOC=debug` (add guard bytes that catch buffer overruns in C extensions), and print allocator statistics with `sys._debugmallocstats()`.

[Back to top ⤴️](#-table-of-contents)

---

## 7. Stage 7: Staff Python Engineer Interview Handbook & Cheatsheet

Questions are grouped from fundamentals to production scenarios. Where an answer depends on the CPython version, the version is stated.

### 7.1 Core Concepts (Q1-Q11)

#### Q1. What is the difference between `is` and `==`?

`==` tests **value equality** by calling `__eq__`; two separate objects with the same data compare equal. `is` tests **identity**: whether both operands are the same object, which in CPython means the same address (`id(a) == id(b)`). `is` cannot be overridden.

Use `is` only for singletons (`None`, `True`, `False`, `NotImplemented`, `Ellipsis`) and your own sentinel objects. Because CPython caches small integers and interns some strings, `a is b` can be `True` for equal small values by accident and `False` for larger ones, so `is` with numbers or strings is a latent bug; CPython emits `SyntaxWarning: "is" with 'int' literal` when it sees one.

#### Q2. What do `*args` and `**kwargs` do?

In a signature, `*args` collects extra positional arguments into a `tuple` and `**kwargs` collects extra keyword arguments into a `dict`. At a call site, `*seq` unpacks an iterable into positional arguments and `**mapping` unpacks a mapping into keyword arguments. A bare `*` in a signature makes the following parameters keyword-only, and `/` makes the preceding ones positional-only (see 2.1). The typical use is forwarding: a decorator's `wrapper(*args, **kwargs)` passes everything through unchanged.

#### Q3. Why are mutable default arguments dangerous, and how do you avoid them?

Defaults are evaluated **once, when the `def` statement runs**, and stored in the function's `__defaults__` tuple. A default list or dict is therefore one shared object; every call that omits the argument and mutates it changes the default for all future calls.

```python
def append_to(val: int, target: list[int] | None = None) -> list[int]:
    if target is None:
        target = []
    target.append(val)
    return target
```

Use `None` (or a private sentinel when `None` is a valid value) and create the object inside the function. For dataclasses, use `field(default_factory=list)`. Ruff's `B006` rule catches the bug.

#### Q4. What is a closure, and why do closures created in a loop all see the last value?

A closure is an inner function that keeps access to variables of the enclosing function after it has returned. CPython stores captured variables in **cell** objects shared between the outer and inner function, so the closure sees the variable's current value, not its value when the closure was created.

```python
funcs = [lambda: i for i in range(3)]
[f() for f in funcs]                 # [2, 2, 2]: all three share the cell for i
funcs = [lambda i=i: i for i in range(3)]
[f() for f in funcs]                 # [0, 1, 2]: the default freezes each value
```

Binding early through a default argument or `functools.partial` fixes it. To *rebind* an enclosing variable from the inner function, declare it `nonlocal`.

#### Q5. What is the difference between a shallow and a deep copy?

A shallow copy (`copy.copy(x)`, `list(x)`, `x[:]`, `dict(x)`) creates a new outer container that holds references to the **same** inner objects, so mutating a nested list is visible through both. A deep copy (`copy.deepcopy(x)`) recursively copies nested objects. It keeps a `memo` dictionary mapping `id(original)` to its copy, which preserves shared references and stops infinite recursion on cyclic graphs. Classes can customise both with `__copy__` and `__deepcopy__`. Deep copies are expensive; immutable data structures often remove the need for them.

#### Q6. What is the difference between `__repr__` and `__str__`?

`__repr__` is the unambiguous developer representation, shown in the REPL, in containers and by `!r` in f-strings; ideally it looks like a constructor call that would recreate the object. `__str__` is the human-facing form used by `str()` and `print()`; if it is missing, Python falls back to `__repr__`. Implement `__repr__` on every class you will ever debug; dataclasses generate one.

#### Q7. What is the difference between `@classmethod` and `@staticmethod`?

A `classmethod` receives the class (`cls`) as its first argument, so it works with subclasses: an alternative constructor such as `Book.from_dict(data)` called on a subclass builds the subclass. A `staticmethod` receives neither the instance nor the class; it is a plain function placed in the class namespace for organisation. Both are implemented as descriptors that change what attribute access returns.

#### Q8. What is the difference between `list.sort()` and `sorted()`?

`list.sort()` sorts the list **in place** and returns `None`, so `x = x.sort()` is a classic bug. `sorted(iterable)` accepts any iterable and returns a **new** list, leaving the input untouched. Both use the same stable algorithm (Timsort with the Powersort merge policy since 3.11) and accept `key=` and `reverse=`. Stability means equal keys keep their original order, so you can sort by a secondary key first and the primary key second, or use a tuple key.

#### Q9. How do `zip()` and `itertools.zip_longest()` differ?

`zip(*iterables)` stops at the **shortest** input and silently drops the rest; `zip(..., strict=True)` (3.10+) raises `ValueError` if lengths differ, which is what you usually want for parallel data. `itertools.zip_longest(*iterables, fillvalue=None)` continues to the **longest** input and pads the missing positions with `fillvalue`.

#### Q10. What is the difference between `__new__` and `__init__`?

`__new__(cls, ...)` is an implicit static method that **creates and returns** the instance; `__init__(self, ...)` **initialises** an instance that already exists and must return `None`. `type.__call__` calls `__new__` first and calls `__init__` only if `__new__` returned an instance of the class. You override `__new__` to subclass immutable types (`int`, `str`, `tuple`, where `__init__` is too late to set the value), to return cached instances, or to implement singletons.

#### Q11. How does the `with` statement work?

`with expr as var:` evaluates `expr` to a context manager, calls its `__enter__()` and binds the return value to `var`, runs the block, and then **always** calls `__exit__(exc_type, exc_value, traceback)`, with three `None`s if the block succeeded. If `__exit__` returns a true value, the exception is suppressed; otherwise it propagates. `contextlib.contextmanager` builds the same protocol from a generator: code before `yield` is the setup, code after it is the cleanup (3.10).

### 7.2 Internals & Performance (Q12-Q24)

#### Q12. How does CPython's small-object allocator (pymalloc) work?

Requests of 512 bytes or less avoid the system `malloc`. Memory comes from the OS in **arenas** (1 MiB on current 64-bit builds), which are split into **pools** (16 KiB), each dedicated to one size class (multiples of 16 bytes on 64-bit). A pool hands out fixed-size **blocks**; freed blocks are linked into a free list stored inside the blocks themselves. Allocation is therefore a few pointer operations with no search.

The trade-off is fragmentation at arena granularity: an arena returns to the OS only when completely empty, so a few long-lived objects can pin a lot of memory after a burst of allocations. Free-threaded builds use mimalloc instead. See [M2](#m2-masterclass-cpython-memory-allocator-pymalloc).

#### Q13. How does CPython detect and collect reference cycles?

Reference counting frees most objects immediately but cannot free a cycle such as `a.other = b; b.other = a`, because each keeps the other's count above zero. The cycle collector tracks container objects in generations. For the generation being collected it copies every object's refcount into a scratch field, then visits every reference **between** objects in the set (`tp_traverse`) and subtracts it. Objects left with a non-zero count are referenced from outside and are roots; everything reachable from a root is alive. The rest is unreachable garbage: finalizers run (PEP 442 made objects with `__del__` collectable) and the objects are freed.

Generations exist because most objects die young: generation 0 is collected often and survivors are promoted, so long-lived objects are scanned rarely. On CPython 3.14 the default thresholds are `(2000, 10, 10)`; `gc.freeze()` moves everything into a permanent generation, which helps forked workers avoid copy-on-write from GC scans.

#### Q14. How does the specialising adaptive interpreter (PEP 659) make Python faster?

Since 3.11, hot instructions are rewritten in place into type-specialised forms after a short warm-up: `BINARY_OP` becomes `BINARY_OP_ADD_INT`, `LOAD_ATTR` becomes `LOAD_ATTR_INSTANCE_VALUE`, `LOAD_GLOBAL` becomes `LOAD_GLOBAL_MODULE`. Inline caches after each instruction store type and dictionary versions, so the fast path is a guard check plus a direct load instead of a dictionary lookup and dynamic dispatch. If a guard fails, the instruction falls back to the generic path and eventually de-specialises.

It works because most Python code is "monomorphic in practice": a given line usually sees the same types every time. You can watch it with `dis.dis(func, adaptive=True)` after warming the function up (M1.4).

#### Q15. Why is `a is b` sometimes `True` for equal integers?

CPython pre-allocates the integers from -5 to 256 at startup and returns those shared, immortal objects whenever an operation produces a value in that range. Larger integers are new objects each time they are computed, so `int("1000") is int("1000")` is `False`. Constants in the same compiled code object are also shared, which is why `a = 1000; b = 1000; a is b` can print `True` in a script and `False` when typed as two REPL lines. None of this is a language guarantee, which is exactly why value comparisons must use `==`.

#### Q16. What is string interning, and when would you call `sys.intern()`?

Interning keeps one canonical object per distinct string in an interpreter-wide table. CPython interns identifiers automatically (variable, attribute and function names, and string constants that look like identifiers), so attribute and dict lookups on those names compare pointers before comparing characters. `sys.intern(s)` adds a runtime string explicitly. It pays off when a program holds millions of copies of a small set of strings, such as tokens in a parser or repeated keys loaded from JSON or logs: memory drops to one copy per distinct value and dictionary lookups get the pointer-equality fast path. Interned strings are immortal since 3.12, so do not intern unbounded user input.

#### Q17. How does `__slots__` save memory, and what does it cost?

`__slots__ = ("x", "y")` makes the class store those attributes in fixed slots at known offsets (implemented as member descriptors) and stops the creation of a per-instance `__dict__` and `__weakref__`. Benefits: smaller instances, slightly faster attribute access, and typos such as `obj.nmae = 1` raise `AttributeError`.

Costs: no dynamic attributes, weak references only if `"__weakref__"` is listed, `functools.cached_property` does not work without a `__dict__`, and every class in the hierarchy must declare `__slots__` or the instance gets a `__dict__` anyway. On CPython 3.11+ regular instances already store attributes inline until something asks for `__dict__`, so measure before assuming the large savings older guides quote. `@dataclass(slots=True)` generates slots for you.

#### Q18. Why does `t[0] += [4]` raise `TypeError` and still change the tuple's list?

```python
t = ([1, 2], 3)
try:
    t[0] += [4]
except TypeError:
    pass
print(t)   # ([1, 2, 4], 3)
```

Augmented assignment on a subscript is three steps: load `t[0]`, call the in-place operator `list.__iadd__([4])` (which extends the list in place and returns it), then store the result back with `t[0] = result`. On 3.14 that is `BINARY_OP 26 ([])`, `BINARY_OP 13 (+=)`, `STORE_SUBSCR`. The mutation in step two succeeds; the store in step three fails because tuples do not support item assignment. The lesson: `+=` is a rebinding operation even when the object mutates in place.

#### Q19. What is the GIL's switch interval?

In the default build a thread that holds the GIL is asked to release it after the switch interval, `sys.getswitchinterval()`, 5 ms by default (`sys.setswitchinterval()` changes it). A waiting thread sets a "drop request" flag; the running thread notices it at the next eval-breaker check, releases the GIL, and the OS decides who runs next. The older bytecode-count mechanism (`sys.setcheckinterval`) was removed in 3.9. Lowering the interval improves responsiveness of I/O threads competing with a CPU-bound thread, at the cost of more switching overhead.

#### Q20. If the GIL serialises bytecode, why do threads help I/O-bound programs?

Because CPython releases the GIL around blocking system calls. While one thread waits for a socket read, a disk write or `time.sleep()`, another thread can run Python code. Many C extensions also release it during long computations (NumPy, hashing, compression). Threads therefore overlap waiting time very effectively, even though only one executes bytecode at any instant. For CPU-bound pure Python work they add overhead without speed-up on the default build.

#### Q21. What is free-threaded CPython and how does it work without the GIL?

PEP 703 added a build without the GIL, experimental in 3.13 and officially supported since 3.14 (PEP 779), installed as `python3.14t`/`python3.15t`. Thread safety comes from **biased reference counting** (the owning thread updates counts without atomics; other threads use atomic operations on a shared field), **immortal objects** and deferred reference counting for heavily shared objects, **mimalloc** as the allocator (thread-local heaps, and a way for the GC to find all objects), and **per-object critical sections** in built-in containers so operations like `list.append` stay atomic.

Trade-offs: single-threaded code is a little slower (roughly 5-10% in 3.14), memory use is higher, and C extensions must be compiled for the free-threaded ABI and declare thread safety; importing one that does not re-enables the GIL. It enables real parallelism for CPU-bound threads, but shared mutable state now needs explicit locking for compound operations.

#### Q22. How does zero-argument `super()` work?

When a method uses `super` (or `__class__`), the compiler creates a hidden cell named `__class__` holding the class being defined. Calling `super()` with no arguments reads that cell and the method's first argument (`self` or `cls`) and builds `super(__class__, self)`: a proxy that looks attributes up in `type(self).__mro__`, starting **after** `__class__`. This is why `super()` follows the instance's MRO rather than the static parent, which makes cooperative multiple inheritance work, and why it fails in a function defined outside a class body.

#### Q23. How do you profile CPU and memory in production Python services?

For CPU, deterministic profilers (`cProfile`, `profiling.tracing`) give exact call counts but slow the program, so they suit benchmarks and tests. In production use a **sampling** profiler that reads stacks from outside the process with near-zero overhead: `python -m profiling.sampling attach PID` on 3.15+, or py-spy and Austin on any version; flame graphs show where wall-clock or CPU time goes.

For memory, `tracemalloc` attributes allocations to source lines and can diff two snapshots; `gc.get_objects()` and `objgraph` help find which object types keep growing and what refers to them; container metrics (RSS over time) tell you whether there is a leak at all. Always establish a baseline first, then change one thing.

#### Q24. How does `functools.singledispatch` choose an implementation?

`singledispatch` keeps a registry mapping types to implementations and a cache keyed by the argument's type (a `WeakKeyDictionary`, so classes can be garbage-collected). On each call it looks at `type(args[0])`; on a cache miss it walks that type's MRO, including virtual subclasses registered with ABCs, to find the most specific registered implementation, caches it, and calls it. After the first call per type, dispatch is a dictionary lookup. `singledispatchmethod` does the same on the first argument after `self`.

### 7.3 Architecture & Design (Q25-Q33)

#### Q25. What is the difference between data and non-data descriptors during attribute lookup?

A **data descriptor** defines `__set__` or `__delete__` (usually plus `__get__`); a **non-data descriptor** defines only `__get__`. `object.__getattribute__` checks data descriptors on the type **before** the instance `__dict__`, then the instance `__dict__`, then non-data descriptors and plain class attributes. So a `property` (data) cannot be shadowed by an instance attribute, while a method (non-data) can be overwritten per instance with `obj.method = something`. This ordering is what lets validation descriptors intercept every assignment (3.3).

#### Q26. How do `@property`, methods, `classmethod` and `staticmethod` use the descriptor protocol?

Functions are non-data descriptors: `function.__get__(instance, owner)` returns a bound method that remembers `instance`, which is why `obj.method()` passes `self` automatically. `classmethod.__get__` binds the owner class instead, and `staticmethod.__get__` returns the underlying function unchanged. `property` is a data descriptor whose `__get__`, `__set__` and `__delete__` call the getter, setter and deleter you supplied, raising `AttributeError` for missing ones. Understanding this makes it straightforward to write your own reusable "smart attributes" for validation, lazy loading or unit conversion.

#### Q27. How does C3 linearisation compute the MRO, and when does it fail?

The MRO of class `C` is `C` followed by the **merge** of its bases' MROs and the list of bases itself. Merge repeatedly takes the first head (first element of a list) that does not appear in the tail of any other list, appends it to the result and removes it everywhere; this keeps three properties: subclasses before parents, the left-to-right order of bases, and monotonicity (a class's MRO is consistent with its parents' MROs).

```text
L(C) = [C] + merge(L(B1), ..., L(Bn), [B1, ..., Bn])
```

If at some step every head appears in some tail, no consistent order exists and class creation fails with `TypeError: Cannot create a consistent method resolution order (MRO)`. The classic cause is listing a base class before its own subclass, as in `class X(object, A)`. See 3.4 for a worked hierarchy.

#### Q28. What is a metaclass, and when is one justified?

A metaclass is the class of a class: as instances are created by calling a class, classes are created by calling their metaclass, `type` by default. Overriding its `__prepare__`, `__new__`, `__init__` or `__call__` lets you control the class namespace, validate or transform class definitions, or change how instances are created. ORMs, enum and ABC machinery use metaclasses.

They are justified only when simpler hooks cannot do the job, because a class can have only one metaclass and combining two libraries that each define one causes a metaclass conflict. Prefer, in order: a class decorator, `__init_subclass__`, `__set_name__`, then a metaclass (3.7).

#### Q29. What is `__init_subclass__` for, and why forward `**kwargs`?

`__init_subclass__(cls, **kwargs)` is called on the parent whenever a subclass is created, receiving class keyword arguments such as `class Plugin(Base, version="2.0")`. It covers registration, validation of subclass definitions and per-subclass configuration without a metaclass. Calling `super().__init_subclass__(**kwargs)` with the remaining keywords keeps it **cooperative**: in a multiple-inheritance hierarchy, each base consumes the keywords it understands and passes the rest along, so several bases can each add behaviour. Swallowing `kwargs` breaks the next class in the MRO silently.

#### Q30. When would you override `__getattr__` versus `__getattribute__`?

`__getattribute__` runs for **every** attribute access. Overriding it is rarely right: it slows everything down, and any `self.x` inside it recurses unless you call `super().__getattribute__` or `object.__getattribute__`. `__getattr__` runs **only when normal lookup raised `AttributeError`**, which makes it the safe hook for proxies, lazy attributes, deprecation shims and wrappers around remote objects. Module-level `__getattr__` (PEP 562) uses the same idea for lazily loaded or deprecated module attributes.

#### Q31. What problem do `contextlib.ExitStack` and `AsyncExitStack` solve?

They manage a number of context managers that is only known at runtime, such as one file per input path or one connection per configured node. Each `enter_context()` (or `enter_async_context()`) enters a manager and pushes its exit callback onto a LIFO stack; `callback()` pushes arbitrary cleanup functions. When the stack closes, callbacks run in reverse order and receive the in-flight exception, exactly as nested `with` blocks would, and if entering the fifth resource fails the first four are still cleaned up. `stack.pop_all()` transfers ownership out, which is useful for "acquire everything or nothing, then hand the resources to a long-lived object".

#### Q32. How do you choose between `threading`, `multiprocessing` and `asyncio`?

Start from the bottleneck. **I/O-bound with blocking libraries** (requests, database drivers without async support): threads or a `ThreadPoolExecutor`; the GIL is released while waiting. **I/O-bound at high concurrency** (thousands of sockets, websockets, fan-out HTTP calls): `asyncio`, where each task costs kilobytes and switching happens only at `await`, but every library in the path must be async or run in a thread. **CPU-bound pure Python**: processes (`ProcessPoolExecutor`) to use several cores, paying for pickling arguments and results; on the free-threaded build threads can do it with shared memory; sub-interpreters (`InterpreterPoolExecutor`, 3.14+) sit in between.

Mixed systems are common: an `asyncio` service that offloads CPU work with `loop.run_in_executor` or `asyncio.to_thread`. The comparison table is in 4.3.

#### Q33. How do guards and captures work in structural pattern matching?

A `case` first tries to match the subject's **shape**: literals compare by equality (or identity for `None`/`True`/`False`), sequence patterns check length and items, mapping patterns check that keys exist, class patterns check `isinstance` and attributes. Bare names **capture** the matched part into a variable; `_` matches anything without binding. A **guard** (`if ...`) is evaluated only after the shape matched and the captures are bound, and if it is false the next case is tried.

```python
match payload:
    case {"type": "event", "data": [int(x), int(y)]} if x > 0:
        handle_coords(x, y)
    case {"type": "event"}:
        handle_other_event(payload)
    case _:
        handle_fallback()
```

Watch for capture-versus-constant mistakes (`case OK:` captures; `case Status.OK:` compares) and note that `str` subjects never match sequence patterns.

### 7.4 Scenario & Debugging Questions (Q34-Q40)

#### Q34. A long-running service's memory grows steadily. How do you find the leak?

**Diagnose.** First confirm it is a leak and not a warm-up or a cache reaching its bound: graph RSS over hours and under constant load. Then reproduce in staging and take two `tracemalloc` snapshots some time apart; `snapshot2.compare_to(snapshot1, "lineno")` ranks the source lines whose allocations grew. Count live objects by type with `collections.Counter(type(o).__name__ for o in gc.get_objects())` at both points to see what accumulates, and use `objgraph.show_backrefs()` or `gc.get_referrers()` on a sample object to find the reference chain that keeps it alive. If Python-level numbers are flat while RSS grows, suspect a C extension or allocator fragmentation (Q12) and switch to `PYTHONMALLOC=malloc` with native tools.

**Typical causes and fixes.** Unbounded module-level caches or registries (bound them, or use `WeakValueDictionary`), `lru_cache` on methods holding `self`, stored exceptions or tracebacks that keep frames alive, listeners never unsubscribed, and tasks that are created but never awaited.

**Prevent.** Add a memory budget alert, keep caches bounded by construction, and run a soak test in CI or staging before releases.

#### Q35. What happens when a task inside an `asyncio.TaskGroup` raises?

The group cancels every other task it still owns, waits for them to finish handling the cancellation, and then raises an `ExceptionGroup` (or `BaseExceptionGroup`) containing every exception that was not a cancellation. The `async with` block does not exit until all children are done, so no task is left running in the background. Callers handle it with `except*` per exception type. If the body of the `async with` itself raises, the same cancellation happens. This is "structured concurrency": task lifetimes are bounded by a lexical block.

#### Q36. Why prefer `asyncio.TaskGroup` over `asyncio.gather()`?

With `gather()` (default `return_exceptions=False`), the first exception propagates to the awaiting caller, but the **other tasks keep running** unsupervised; their results and later exceptions are lost unless you cancel and await them yourself, which is a frequent source of "Task exception was never retrieved" warnings and leaked work. `TaskGroup` (3.11+) cancels the siblings, waits for them and reports all failures together in an `ExceptionGroup`. Keep `gather(..., return_exceptions=True)` for the case where you genuinely want every result or error side by side.

#### Q37. What is the difference between `await coro()` and `asyncio.create_task(coro())`?

`await coro()` runs the coroutine **inline**: the caller is suspended until it completes, so two awaits in a row run sequentially. `asyncio.create_task(coro())` wraps the coroutine in a `Task` and schedules it on the event loop immediately; it runs concurrently with the caller, which can continue and await the task later. Keep a reference to every task you create (or use a `TaskGroup`): the loop holds only weak references, so an unreferenced task can be garbage-collected before it finishes.

#### Q38. How do generators and native coroutines differ?

Both are resumable frames. A **generator** (`def` with `yield`) is an iterator driven by `next()` and `send()`; its code object has the `CO_GENERATOR` flag. A **native coroutine** (`async def`) returns a coroutine object with the `CO_COROUTINE` flag; it is not iterable, it is driven by an event loop through `await` (which calls `__await__`), and `await` is only valid inside `async def`, which lets the compiler reject mixing the two models. Historically coroutines were built on generators (`yield from`, `@asyncio.coroutine`, removed in 3.11); the separate type exists so that "produces values" and "waits for I/O" cannot be confused.

#### Q39. Latency of an async FastAPI endpoint spikes under load, but CPU is low. How do you find the cause?

**Diagnose.** Low CPU with high latency in an async service usually means the event loop is **blocked** or starved. Enable asyncio debug mode in staging (`PYTHONASYNCIODEBUG=1` or `loop.set_debug(True)`) and lower `loop.slow_callback_duration`; it logs every callback that holds the loop longer than the threshold, with its source. Take a sampling profile of the live worker (`python -m profiling.sampling attach PID` on 3.15+, or py-spy), and on 3.14+ run `python -m asyncio pstree PID` to see what each task is awaiting. Look for synchronous calls inside `async def` handlers: `requests.get`, a synchronous database driver, `time.sleep`, large JSON encoding, or file I/O.

**Fix.** Replace blocking libraries with async ones (httpx, asyncpg), move unavoidable blocking or CPU work to `await asyncio.to_thread(...)` or a process pool, or declare the endpoint as a plain `def` so FastAPI runs it in its thread pool. Add timeouts to every outbound call.

**Prevent.** Add a latency SLO alert, a load test in CI for hot endpoints, and a lint rule or review checklist item against blocking calls in `async def` (ruff's `ASYNC` rules flag many of them).

#### Q40. Tests pass on your laptop but CI fails with `ModuleNotFoundError: No module named 'app'`. What do you check?

**Diagnose.** The error means `app` is not on `sys.path` in CI. Print `sys.path` and the working directory in the failing step. Usual differences: CI runs `pytest` from another directory; locally the package was installed in editable mode (`pip install -e .`) or `PYTHONPATH` was set in your shell; a missing `tests/__init__.py` changes how pytest computes the root to insert; or the module name collides with an installed package.

**Fix.** Make import resolution explicit and identical everywhere: run `python -m pytest` from the project root, and set `pythonpath = .` in `pytest.ini` (this repo does), or install the project into the CI environment. Avoid relying on the current directory implicitly.

**Prevent.** Run the exact CI command locally (`python -m pytest -q` in a fresh venv), keep one source of truth for test configuration, and fail fast with an import smoke test (`python -c "import app"`) before the suite.

### 7.5 Staff Cheatsheet

| Need | Python answer | Gotcha |
| --- | --- | --- |
| Fresh isolated environment | `uv venv` or `python -m venv .venv` | Never upgrade a venv in place across minor versions |
| Exact money arithmetic | `Decimal("19.99")` | `Decimal(19.99)` keeps the float error |
| Compare floats | `math.isclose(a, b)` | `0.1 * 3 != 0.3` |
| Missing-key default | `d.get(k, default)`, `defaultdict(list)` | `setdefault` evaluates its default every call |
| Count things | `Counter(items).most_common(n)` | Ties keep insertion order |
| Fast membership | `set` / `frozenset` | Elements must be hashable |
| Queue / sliding window | `deque(maxlen=n)` | Indexing the middle is O(n) |
| Lazy large input | generator functions, `yield from` | Iterators are single-use |
| Chunk an iterable | `itertools.batched(it, n)` (3.12+) | Last chunk may be short unless `strict=True` |
| Memoise a pure function | `@functools.cache` | Unbounded; arguments must be hashable |
| Immutable record | `@dataclass(frozen=True, slots=True, kw_only=True)` | Write in `__post_init__` with `object.__setattr__` |
| Interface without inheritance | `class P(Protocol)` | `runtime_checkable` checks names, not signatures |
| Generic class | `class Repo[K, V]:` (3.12+) | Variance is inferred |
| Translate an error | `raise DomainError(...) from exc` | `from None` hides the cause |
| Several errors at once | `ExceptionGroup`, `except*` | `except*` cannot be mixed with `except` in one `try` |
| Guaranteed cleanup | `with`, `ExitStack` | Do not rely on `__del__` |
| Concurrent I/O | `asyncio.TaskGroup` | Any blocking call stalls every task |
| CPU parallelism | `ProcessPoolExecutor`, free-threaded build | Arguments are pickled; C extensions must support `t` builds |
| Find slow code in production | `python -m profiling.sampling attach PID` (3.15+) | Deterministic profilers distort timings |
| Find memory growth | `tracemalloc` snapshots, `compare_to` | `sys.getsizeof` is shallow |
| Faster startup | `lazy import` (3.15+), `python -X importtime` | Import errors move to first use |

[Back to top ⤴️](#-table-of-contents)

---

## 🧪 Example Projects

| Project | Builds on | What you practise | Stretch goal |
| --- | --- | --- | --- |
| [Bookshelf API starter](./app) (in this repo) | [Stages 1-3](#1-stage-1-toolchain-syntax--core-types) | ISBN validation, `match`, comprehensions, generators, frozen dataclasses, protocols, exception hierarchy, FastAPI routes | Add the loans feature from the [3.13 exercise](#313-hands-on-exercise) and persist to SQLite |
| [CPython internals lab](./src) (in this repo) | [Stage 6.3](#63-the-cpython-internals-lab-src), [M1](#m1-masterclass-cpython-compiler-bytecode--the-adaptive-interpreter) | `dis`, `gc`, descriptors, metaclasses, a toy event loop | Add an endpoint that diffs two `tracemalloc` snapshots |
| Log analyser CLI | [2.8](#28-iterators-and-generators), [2.9](#29-the-collections-module) | Generator pipelines over multi-GB files, `Counter`, `argparse`, `pathlib` | Parallelise by file with `ProcessPoolExecutor` and compare with the free-threaded build |
| Markdown link checker | [2.11](#211-modules-packages-and-imports), [4.4](#44-asyncio-architecture-event-loop-coroutines-and-taskgroups) | Regex extraction, `asyncio.TaskGroup` with bounded concurrency, timeouts | Cache results with ETags and report with `ExceptionGroup` per file |
| Plugin-based report generator | [3.6](#36-abstract-base-classes-protocols-and-generics), [3.7](#37-class-creation-metaclasses-and-__init_subclass__) | `Protocol`, `__init_subclass__` registries, entry points | Load plugins lazily with `lazy import` on 3.15 |
| Rate limiter library | [2.4](#24-first-class-functions-lambdas-and-decorators), [3.10](#310-context-managers-and-resource-cleanup) | Decorators with `ParamSpec`, token bucket maths, context managers, `time.monotonic` | Add an async version and property-based tests with Hypothesis |
| Typed config loader | [1.10](#110-type-hints-the-basics), [3.5](#35-dataclasses-enums-and-immutable-records) | `tomllib`, dataclasses, `ChainMap` for env-over-file precedence | Generate JSON Schema and validate with Pydantic |
| Job queue worker | [4.3](#43-concurrency-matrix-threading-vs-multiprocessing-vs-asyncio), [6.1](#61-profiling-memory-leaks-and-observability) | `multiprocessing` queues, graceful shutdown with signals, profiling | Swap processes for `InterpreterPoolExecutor` (3.14+) and measure |

## 📝 Cheat Sheets

### CLI / Commands

```bash
python --version                         # interpreter version
python -m venv .venv                     # create a virtual environment
source .venv/bin/activate                # activate (Windows: .venv\Scripts\Activate.ps1)
python -m pip install -r requirements.txt
python -m pip freeze > requirements.lock # snapshot exact versions
uv python install 3.15                   # install a managed interpreter
uv venv --python 3.15                    # venv with that interpreter
uv pip install -r requirements.txt       # fast install
uv run pytest -q                         # run inside the project venv
python -m pytest -q                      # run tests
python -m pytest -x --lf                 # stop at first failure, rerun last failures
python -m pytest --cov=app --cov-report=term-missing
ruff check . --fix                       # lint and autofix
ruff format .                            # format
mypy --strict app                        # type-check
python -i script.py                      # run, then drop into the REPL
python -c "import sys; print(sys.path)"  # where imports come from
python -X importtime -m app 2> imp.log   # import cost per module
python -X dev script.py                  # extra runtime checks and warnings
python -W error::DeprecationWarning -m pytest
python -m cProfile -s tottime script.py  # deterministic profile
python -m profiling.sampling run --flamegraph -o out.html script.py   # 3.15+
python -m pdb script.py                  # debugger; breakpoint() inside code
python -m pdb -p PID                     # attach to a running process (3.14+)
python -m asyncio pstree PID             # async task tree of a live process (3.14+)
python -m http.server 8000               # serve the current directory
python -m json.tool data.json            # pretty-print JSON
python -m timeit "sum(range(1000))"      # micro-benchmark
python -m dis script.py                  # disassemble a file
python -m app                            # run the starter API on $PORT
```

### Syntax / API Quick Reference

| Task | Code |
| --- | --- |
| f-string with format | `f"{price:,.2f} {ratio:.0%} {name!r:>10}"` |
| Template string (3.14+) | `t"<p>{user}</p>"` |
| Conditional expression | `x if cond else y` |
| Walrus | `if (m := pattern.search(s)):` |
| Unpacking | `first, *rest = items` |
| Merge dicts | `merged = a \| b` |
| Comprehensions | `[f(x) for x in xs if p(x)]`, `{k: v for k, v in pairs}` |
| Generator expression | `sum(b.pages for b in books)` |
| Keyword-only params | `def f(a, *, flag=False):` |
| Positional-only params | `def f(a, b, /):` |
| Decorator | `@functools.wraps(fn)` inside a wrapper |
| Pattern matching | `match cmd.split(): case ["add", x]: ...` |
| Dataclass | `@dataclass(frozen=True, slots=True)` |
| Enum | `class Status(StrEnum): DONE = "done"` |
| Protocol | `class Repo(Protocol): def get(self, k): ...` |
| Generic | `class Box[T]: ...`, `def first[T](xs: list[T]) -> T:` |
| Type alias | `type Isbn = str` |
| Context manager | `@contextmanager` with one `yield` |
| Exception chaining | `raise AppError("msg") from exc` |
| Exception notes | `exc.add_note("row 7")` |
| Exception groups | `except* ValueError as eg:` |
| Lazy import (3.15+) | `lazy import json` |
| Async structured concurrency | `async with asyncio.TaskGroup() as tg: tg.create_task(job())` |

## 📚 Resources

- [Python documentation](https://docs.python.org/3/)
- [What's New in Python 3.15](https://docs.python.org/3.15/whatsnew/3.15.html)
- [What's New in Python 3.14](https://docs.python.org/3/whatsnew/3.14.html)
- [The Python Tutorial](https://docs.python.org/3/tutorial/)
- [The Python Language Reference](https://docs.python.org/3/reference/)
- [The Python Standard Library](https://docs.python.org/3/library/)
- [Python Enhancement Proposals (PEPs)](https://peps.python.org/)
- [Python release status and downloads](https://www.python.org/downloads/)
- [Python Developer's Guide (CPython internals)](https://devguide.python.org/)
- [CPython source repository](https://github.com/python/cpython)
- [Python Packaging User Guide](https://packaging.python.org/)
- [Python Insider (official blog)](https://blog.python.org/)

## 🤝 Contributing

Contributions are welcome. Read the [contributing guide](https://github.com/TheLearningHubOrg/.github/blob/main/CONTRIBUTING.md) and the [code of conduct](https://github.com/TheLearningHubOrg/.github/blob/main/CODE_OF_CONDUCT.md) before you open a pull request. Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/), which drive the automated changelog.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Python](https://www.python.org/) and the CPython core developers
- [FastAPI](https://fastapi.tiangolo.com/) and [Starlette](https://www.starlette.io/) for the starter's HTTP layer
- [Pydantic](https://docs.pydantic.dev/) for request validation
- [uvicorn](https://www.uvicorn.org/) as the ASGI server
- [pytest](https://docs.pytest.org/) and [Ruff](https://docs.astral.sh/ruff/) for testing and linting
- [Rich](https://rich.readthedocs.io/) for the internals lab CLI output

## 🌐 Connect with me

- [Twitter](https://twitter.com/manthan_ank)
- [LinkedIn](https://www.linkedin.com/in/manthanank)
- [Facebook](https://www.facebook.com/manthanank/)
- [Instagram](https://www.instagram.com/manthan_ank/)
- [YouTube](https://www.youtube.com/@manthanank)
- [GitHub](https://github.com/manthanank)

## ☕ Support

If you like this learning repository and find it useful, consider buying me a coffee or sponsoring me through GitHub Sponsors. Your support helps me keep these guides up to date. Thank you!

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-donate-FFDD00?logo=buymeacoffee&logoColor=000)](https://www.buymeacoffee.com/manthanank)

[![Sponsor Me](https://img.shields.io/badge/Sponsor-GitHub-green?logo=github)](https://github.com/sponsors/manthanank)

---

Show your support by 🌟 the repository.

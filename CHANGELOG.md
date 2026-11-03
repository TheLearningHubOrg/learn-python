# [2.1.0](https://github.com/TheLearningHubOrg/learn-python/compare/v2.0.0...v2.1.0) (2026-11-03)


### Features

* restructure the README into the 7-stage standard: versions and migration section for Python 3.12 to 3.15, a generated table of contents, numbered stages, masterclasses and a 40-question interview handbook
* deepen Stages 1-3 (toolchain and core types; functions, data structures and modules; classes, object model, memory and errors) with diagrams, line-by-line tables, pitfalls, best practices and exercises
* add the bookshelf starter project (`app/`) with pytest suites for each stage and a FastAPI HTTP layer
* add CI (ruff, pytest on Python 3.12/3.13/3.14, Docker smoke test), a multi-stage Python 3.14 Dockerfile, `.dockerignore` and the PA_TOKEN-guarded release workflow


### Bug Fixes

* disable the internals lab's `/api/sandbox/execute` endpoint unless `LEARN_PYTHON_ENABLE_SANDBOX=1` is set, because a keyword blocklist around `exec()` is not a sandbox
* fix the `steps:check_*` expressions in the release and Docker workflows, which never evaluated
* correct outdated internals facts in the README (C3 origin, PEG parser output, pymalloc arena and pool sizes, comprehension inlining, list growth pattern, 3.14 bytecode output)



## 2.0.0 (2025-09-05)


### Features

* CPython internals lab: bytecode disassembler, memory model and GC explorer, event-loop scheduler, descriptor and metaclass validators, FastAPI sandbox API and dashboard



## 1.0.0 (2025-01-01)


### Features

* initial guide covering syntax, control flow, functions and the standard library basics

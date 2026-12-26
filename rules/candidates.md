# Candidates

Not rules. Nothing enforces these yet. When a check exists, move the note into [general.md](general.md) or a language file and give it an ID.

- Cross-module `_private` imports. Too many for one change.
- [`trusts/backends.py`](https://github.com/django-trusts/django-trusts/blob/7139aaa51cd417466cc368b3b8669cb8ecbbae18/trusts/backends.py) constructs `RegistrationListener` and calls `build_app_catalog`. Needs a catalog-constructor design change.
- File-layout allowlist. `trusts.utils` is still named by pinned [`migrates.md`](https://github.com/django-trusts/django-trusts-zero/blob/997274b70519ffd2874c9c7db1657d817ff98062/migrates.md) at `997274b`.
- Docstrings that restate the code. Too many for one change.

The four notes below come from <https://x.com/0xRajat/status/2130248604271161623>.

- Branded ids at boundaries. Org, user, and trust ids should be a `NewType` (or another nominal type) where they enter the program. mypy or pyright can tell two `NewType`s apart. An AST scan cannot see the type.
- ORM queries inside loops. A query in a loop is the Django N+1. `assertNumQueries` on the test that hits the loop catches it. An AST scan cannot see which call reaches the database.
- A permission check before a destructive agent tool. The tool should refuse until the caller has shown a permission check. That is a test of the tool, not an AST pattern.
- Token budgets and call limits on agent loops. The loop should stop at a configured budget. A test of the loop enforces the limit.

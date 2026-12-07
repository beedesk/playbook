# Candidates

Not rules. Nothing enforces these yet. When a check exists, move the note into [general.md](general.md) or a language file and give it an ID.

- Cross-module `_private` imports. 96 in django-trusts; too big for one PR.
- `backends.py` constructing `RegistrationListener` / `build_app_catalog`. Needs a Catalog-constructor design change.
- File-layout allowlist. `trusts.utils` is still used by pinned Zero `997274b` and `docs/source/migrates.md`.
- Restating docstrings. Hundreds; too big for one PR.

# Python

## PY-LAYOUT: public surface first

- **Rule:** The main class or entry point and its public methods come first. Private helpers go at the bottom.
- **Why:** A reader meets the public surface before the helpers that serve it.
- **Applies to:** Python modules.
- **Exceptions:** none
- **Enforced by:** manual review (pull request body layout check)
- **Evidence:** [django-trusts #382](https://github.com/django-trusts/django-trusts/pull/382) put `_constant_true_guard` above `class Operand`.

## PY-STMT-BUDGET: report statement growth

- **Rule:** Do not grow statement counts in library code without a reason. Report before and after counts as `ast.stmt` nodes over the package.
- **Why:** The count is how a reviewer sees whether the library got larger.
- **Applies to:** Library packages.
- **Exceptions:** Growth the pull request gives a reason for, in the statement delta.
- **Enforced by:** manual review
- **Evidence:** none recorded

## PY-IMPORT-CYCLE: no import cycles

- **Rule:** No import cycles, including cycles that use a function-level import.
- **Why:** A cycle couples modules that should load on their own. Hiding one import inside a function still couples them.
- **Applies to:** Python packages.
- **Exceptions:** none
- **Enforced by:** [`tests/core/test_import_cycles.py`](https://github.com/django-trusts/django-trusts/blob/dev/tests/core/test_import_cycles.py)
- **Evidence:** [django-trusts #385](https://github.com/django-trusts/django-trusts/pull/385), proven on commit `4f4c75d` (conditions and trivalent).

## PY-APPS-NO-IMPORTS: apps.py imports nothing from its package

- **Rule:** A Django app's `apps.py` imports nothing from its own package at module level.
- **Why:** `apps.py` configures the app. A module-level import of that same package runs the package while configuration is still loading.
- **Applies to:** Django `apps.py` modules.
- **Exceptions:** none
- **Enforced by:** [`tests/core/test_apps_imports.py`](https://github.com/django-trusts/django-trusts/blob/dev/tests/core/test_apps_imports.py)
- **Evidence:** [django-trusts #386](https://github.com/django-trusts/django-trusts/pull/386), proven on `f7a151c`.

## PY-REEXPORT-DOCUMENTED: re-exports are documented public API

- **Rule:** A re-export is allowed only when it is documented public API, following Django's convention (for example, exposing `trusts.decorators` names at `trusts`).
- **Why:** An undocumented re-export publishes a name the package did not agree to support.
- **Applies to:** Package re-exports.
- **Exceptions:** none
- **Enforced by:** [`tests/core/test_public_reexports.py`](https://github.com/django-trusts/django-trusts/blob/dev/tests/core/test_public_reexports.py) (`PUBLIC_REEXPORTS`; each entry points to docs)
- **Evidence:** [django-trusts #383](https://github.com/django-trusts/django-trusts/pull/383) caught the 17-name `trusts/core.py` shim.

## PY-PUBLIC-API-IMPORTS: import Core and catalog through the public API

- **Rule:** Consumers import a library's Core and catalog only through its public API.
- **Why:** An import of a catalog internal is a dependency the library cannot move.
- **Applies to:** Code that consumes a library.
- **Exceptions:** none
- **Enforced by:** [`scripts/check_public_core_api.py`](https://github.com/django-trusts/django-trusts-zero/blob/21c3a32737e7334996c1c546e6ee28361095d343/scripts/check_public_core_api.py)
- **Evidence:** [django-trusts-zero #64](https://github.com/django-trusts/django-trusts-zero/pull/64). Zero `dev` does not have this file yet; the link is the check on that pull request's head.

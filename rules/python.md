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
- **Enforced by:** [`tests/core/test_import_cycles.py`](https://github.com/django-trusts/django-trusts/blob/558cb01705330243063eaa3348bbb89c9dcc6831/tests/core/test_import_cycles.py)
- **Evidence:** [django-trusts #385](https://github.com/django-trusts/django-trusts/pull/385). An earlier form of the check is [`tests/core/test_no_function_imports.py`](https://github.com/django-trusts/django-trusts/blob/4f4c75d2c36b4bf8dfe16d2be5f396216b2ae1b4/tests/core/test_no_function_imports.py).

## PY-APPS-NO-IMPORTS: apps.py imports nothing from its package

- **Rule:** A Django app's `apps.py` imports nothing from its own package at module level.
- **Why:** `apps.py` configures the app. A module-level import of that same package runs the package while configuration is still loading.
- **Applies to:** Django `apps.py` modules.
- **Exceptions:** none
- **Enforced by:** [`tests/core/test_apps_imports.py`](https://github.com/django-trusts/django-trusts/blob/117e501775077d789581b184e18f9ab9801c5227/tests/core/test_apps_imports.py)
- **Evidence:** [django-trusts #386](https://github.com/django-trusts/django-trusts/pull/386).

## PY-REEXPORT-DOCUMENTED: re-exports are documented public API

- **Rule:** A re-export is allowed only when it is documented public API, following Django's convention (for example, exposing `trusts.decorators` names at `trusts`).
- **Why:** An undocumented re-export publishes a name the package did not agree to support.
- **Applies to:** Package re-exports.
- **Exceptions:** none
- **Enforced by:** [`tests/core/test_public_reexports.py`](https://github.com/django-trusts/django-trusts/blob/f57a3016f470af57ecd151ea787222e79c2124fa/tests/core/test_public_reexports.py) (`PUBLIC_REEXPORTS`; each entry points to docs)
- **Evidence:** [django-trusts #383](https://github.com/django-trusts/django-trusts/pull/383) caught the 17-name `trusts/core.py` shim.

## PY-PUBLIC-API-IMPORTS: import Core and catalog through the public API

- **Rule:** Consumers import a library's Core and catalog only through its public API.
- **Why:** An import of a catalog internal is a dependency the library cannot move.
- **Applies to:** Code that consumes a library.
- **Exceptions:** none
- **Enforced by:** [`scripts/check_public_core_api.py`](https://github.com/django-trusts/django-trusts-zero/blob/21c3a32737e7334996c1c546e6ee28361095d343/scripts/check_public_core_api.py)
- **Evidence:** [django-trusts-zero #64](https://github.com/django-trusts/django-trusts-zero/pull/64).

## PY-SQL-NO-INTERPOLATION: no interpolated SQL

- **Rule:** `cursor.execute`, `cursor.executemany`, `Model.objects.raw`, `RawSQL`, and `.extra(where=`, `select=)` must not receive an f-string, `%` formatting, `.format()`, or `+` concatenation. Pass placeholders and a params sequence.
- **Why:** [django-trusts](https://github.com/django-trusts/django-trusts) compiles permission SQL. An interpolated string is executable SQL.
- **Example:** `cursor.execute("SELECT id FROM t WHERE id = %s", [user_id])`.
- **Applies to:** Those call expressions. The check looks at the argument expression, not a name assigned earlier.
- **Exceptions:** A nested function or lambda inside the argument is outside the check.
- **Enforced by:** [`playbook_checks.rules`](../checks/python/playbook_checks/rules.py) and [`test_sql_flags_every_interpolation`](../tests/test_py_sql_no_interpolation.py)
- **Evidence:** none recorded

## PY-NO-SILENT-EXCEPT: no bare or swallowed exceptions

- **Rule:** No bare `except:`. No `except Exception` or `except BaseException` whose body is only `pass`, `...`, or `continue`.
- **Why:** That handler hides the failure, including `KeyboardInterrupt` and `SystemExit` when the type is bare or `BaseException`.
- **Example:** `except ValueError: log(exc)` names the error and does something with it.
- **Applies to:** `except` handlers.
- **Exceptions:** A specific exception type may use `pass`. A broad handler that logs or re-raises is fine.
- **Enforced by:** [`playbook_checks.rules`](../checks/python/playbook_checks/rules.py) and [`test_silent_except_flags_bare_and_swallowed`](../tests/test_py_no_silent_except.py)
- **Evidence:** none recorded

## PY-SUPPRESSION-NEEDS-REASON: a suppression names a code and a reason

- **Rule:** `# noqa`, `# type: ignore`, and `# pragma: no cover` name a code and carry a reason (`# noqa: E501 -- layout keeps this line`). `@pytest.mark.skip`, `skipif`, `xfail`, and `unittest.skip` / `skipIf` / `skipUnless` take `reason=` or a reason string.
- **Why:** A suppression with no code and no reason hides a finding nobody can revisit.
- **Example:** `# type: ignore[attr-defined] -- the stub omits this field`.
- **Applies to:** Comment directives read with `tokenize`, and those decorators.
- **Exceptions:** For `# pragma: no cover`, the code is `no cover`. The reason is still required.
- **Enforced by:** [`playbook_checks.rules`](../checks/python/playbook_checks/rules.py) and [`test_suppression_flags_missing_code_or_reason`](../tests/test_py_suppression_needs_reason.py)
- **Evidence:** none recorded

## PY-NO-EVAL: no dynamic code from data

- **Rule:** `eval`, `exec`, and `compile` may run only on a string or bytes literal.
- **Why:** A non-literal argument runs code that came from data.
- **Example:** Remove the call, or pass a literal such as `compile("value = 1", "<memory>", "exec")`.
- **Applies to:** Direct calls, and the same calls on `builtins` or `__builtins__`.
- **Exceptions:** A local alias of the builtin is outside this check. `ast.literal_eval` is a different function.
- **Enforced by:** [`playbook_checks.rules`](../checks/python/playbook_checks/rules.py) and [`test_eval_flags_non_literal`](../tests/test_py_no_eval.py)
- **Evidence:** none recorded

## PY-ENV-IN-CONFIG-ONLY: environment reads stay in config modules

- **Rule:** `os.environ` and `os.getenv` appear only in configured modules. The default list is `settings.py`, a `settings/` package, `config.py`, and `conftest.py`.
- **Why:** A module that reads the environment hides configuration in the caller. Tests and apps should receive the value.
- **Example:** Read `os.getenv("TOKEN")` in `settings.py` and pass `token` into the app.
- **Applies to:** `import os` / `from os import environ, getenv`, including aliases.
- **Exceptions:** A repo replaces the default list with `allowed` under `[tool.playbook.rules."PY-ENV-IN-CONFIG-ONLY"]`.
- **Enforced by:** [`playbook_checks.rules`](../checks/python/playbook_checks/rules.py) and [`test_env_flags_outside_configured_modules`](../tests/test_py_env_in_config_only.py)
- **Evidence:** none recorded

## PY-LLM-GATEWAY-ONLY: LLM clients live in the gateway

- **Rule:** Importing `openai`, `anthropic`, `xai`, or the other configured SDKs, and constructing their clients, is allowed only in configured gateway modules. The rule is off until a repo turns it on.
- **Why:** One module should own the client, the timeout, and the credentials. Every other import is a second gateway.
- **Example:** `from openai import OpenAI` belongs in the gateway module named by `allowed`.
- **Applies to:** Imports of the configured SDK prefixes, and direct client construction from those imports.
- **Exceptions:** Off by default. A client object passed in from elsewhere is outside this check. Set `sdks` to replace the default prefix list.
- **Enforced by:** [`playbook_checks.rules`](../checks/python/playbook_checks/rules.py) and [`test_llm_flags_import_and_client_outside_gateway`](../tests/test_py_llm_gateway_only.py)
- **Evidence:** none recorded

## PY-MODEL-NAME-REGISTRY: model ids live in the registry

- **Rule:** String literals that look like model ids (`gpt-*`, `claude-*`, `grok-*`, `gemini-*`, `o1` / `o3` / `o4` with an optional suffix) appear only in configured registry modules. The rule is off until a repo turns it on.
- **Why:** A model id copied into a caller drifts from the list the product actually ships.
- **Example:** `PRIMARY = "gpt-4o"` belongs in the registry module named by `allowed`. Callers import that name.
- **Applies to:** String literals, including strings inside f-strings and docstrings, when the rule is enabled.
- **Exceptions:** Off by default. Words that only share a prefix (`gpt`, `photo1`, `o2`, `o10`) are not ids.
- **Enforced by:** [`playbook_checks.rules`](../checks/python/playbook_checks/rules.py) and [`test_model_ids_flag_literals_outside_registry`](../tests/test_py_model_name_registry.py)
- **Evidence:** none recorded

# Rules

This playbook records a decision only when a check already enforces it. The check (a test, a linter, a type checker, or CI) is the rule. The entry stores the why and the evidence, so the next change does not have to rediscover them.

An idea with no check belongs in [candidates.md](candidates.md). It is not a rule.

## How to read an entry

Entries live in [general.md](general.md) or in one file per language ([python.md](python.md), [ecmascript.md](ecmascript.md)).

The heading is `## <ID>: <short title>`. The ID is stable (`GEN-PR-PROCESS`, `PY-IMPORT-CYCLE`). The fields are:

- **Rule** — the constraint, in one or two sentences.
- **Why** — the failure that constraint prevents.
- **Applies to** — where it binds.
- **Exceptions** — the cases that do not bind. `none` when there are none.
- **Enforced by** — a link to the check, or `manual review`.
- **Evidence** — the pull request or commit that showed the rule was needed.
- **Example** — optional. A language rule can show one passing example. The check stays in the test.

Read the entry for the why. Follow the link for the check. The entry does not restate the check.

## How to add an entry

Each new rule ships with an automated check and a test that fails when the violation comes back. A weekly scan only finds candidates. See [GEN-RULE-SHIPS-WITH-CHECK](general.md#gen-rule-ships-with-check-a-rule-lands-with-its-check).

1. Ship the check and a test that fails when the rule is broken. Name that check in **Enforced by**. When review is the check, write `manual review`. When nothing checks it, add one line to [candidates.md](candidates.md) and stop.
2. Put a cross-language rule in [general.md](general.md). Put a language rule in `rules/<language>.md`, and create that file for the first rule of a language.
3. Add `## <ID>: <short title>`. Keep the ID forever. Do not rename it.
4. Fill the six fields. Link the check. Leave its logic in the test.
5. Open the pull request as **Ready for review** after the [local checks](../workflows/feature.md#how-we-work). The body carries a layout check and the statement delta ([GEN-PR-BODY-PROOF](general.md#gen-pr-body-proof-show-layout-and-the-statement-delta)). Bots do not merge ([GEN-PR-PROCESS](general.md#gen-pr-process-ready-for-review-merge-commits-bots-do-not-merge)).

## Install the Python checks

`playbook-checks` is the package in this repository. Another repo installs a ref and keeps one test:

```
pip install "git+https://github.com/beedesk/playbook@<ref>"
```

```python
from playbook_checks.pytest import assert_clean

def test_playbook_rules():
    assert_clean("trusts")
```

`assert_clean` reads `[tool.playbook]` from the nearest `pyproject.toml`, or from `playbook.toml`. The CLI is the same scan: `python -m playbook_checks <paths>`. It exits nonzero and prints `file:line RULE-ID` plus how to fix the hit.

The package requires Python 3.11 or newer. Configuration is read with `tomllib`. The scan uses `ast` and `tokenize`.

While this repository is private, CI in a consumer repo needs a token or a deploy key to install it.

```toml
[tool.playbook.rules."PY-ENV-IN-CONFIG-ONLY"]
enabled = true
allowed = ["settings.py", "settings/", "config.py", "conftest.py"]

[tool.playbook.rules."PY-LLM-GATEWAY-ONLY"]
enabled = false
allowed = []

[tool.playbook.rules."PY-MODEL-NAME-REGISTRY"]
enabled = false
allowed = []
```

A rule omitted from the table keeps its default. The SQL, silent-except, suppression, eval, and environment rules default on. The gateway and model-id rules default off.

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

Read the entry for the why. Follow the link for the check. The entry does not restate the check.

## How to add an entry

1. Confirm a check fails when the rule is broken. Name that check in **Enforced by**. When review is the check, write `manual review`. When nothing checks it, add one line to [candidates.md](candidates.md) and stop.
2. Put a cross-language rule in [general.md](general.md). Put a language rule in `rules/<language>.md`, and create that file for the first rule of a language.
3. Add `## <ID>: <short title>`. Keep the ID forever. Do not rename it.
4. Fill the six fields. Link the check. Leave its logic in the test.
5. Open a draft pull request. The body carries a layout check and the statement delta ([GEN-PR-BODY-PROOF](general.md#gen-pr-body-proof-show-layout-and-the-statement-delta)). Bots do not merge ([GEN-PR-PROCESS](general.md#gen-pr-process-drafts-merge-commits-bots-do-not-merge)).

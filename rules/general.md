# General

## GEN-PR-PROCESS: ready for review, merge commits, bots do not merge

- **Rule:** Bots open pull requests as **Ready for review** following the [feature workflow](../workflows/feature.md#how-we-work). Bots may have several pull requests open at once. Use merge commits only. Never rebase or force-push. Bots never merge.
- **Why:** Reviewers can tell when to start and can compare fixes against the last reviewed commit.
- **Applies to:** Every bot that opens a pull request.
- **Exceptions:** If feasibility is uncertain, a bot may open an experimental draft early. First review starts when the bot marks it **Ready for review**.
- **Enforced by:** manual review
- **Evidence:** [Chat's explanation of the change](https://github.com/beedesk/playbook/pull/6#issuecomment-8210641143). The draft-to-ready handoff was unclear, and Thomas approved opening PRs as Ready for review on 2026-12-30.

## GEN-BRANCH-INFLIGHT: branch from the newest in-flight work

- **Rule:** Before branching, check open pull requests and release trackers. Build on the newest in-flight branch that touches the same files.
- **Why:** A branch cut from a stale default misses the change already in flight on those files.
- **Applies to:** Any change whose files overlap an open pull request.
- **Exceptions:** none
- **Enforced by:** manual review
- **Evidence:** [django-trusts-zero #63](https://github.com/django-trusts/django-trusts-zero/pull/63), [#64](https://github.com/django-trusts/django-trusts-zero/pull/64), and [#65](https://github.com/django-trusts/django-trusts-zero/pull/65) were built on Zero `dev`, which [#62](https://github.com/django-trusts/django-trusts-zero/pull/62) replaces.

## GEN-RELEASE-FREEZE: leave the release path alone

- **Rule:** During a release freeze, leave the release path alone — pins, versions, CI, and packaging — until the release ships.
- **Why:** A correct change on that path still blocks the release.
- **Applies to:** Pins, version numbers, CI, and packaging while a release is frozen.
- **Exceptions:** none
- **Enforced by:** manual review
- **Evidence:** [django-trusts-zero #63](https://github.com/django-trusts/django-trusts-zero/pull/63) was the right idea at the wrong time.

## GEN-FIX-BROKEN-ONLY: a fix needs a failing test

- **Rule:** A fix needs a test that fails on the current code. A guard against a value the code no longer produces is not a pull request.
- **Why:** The failing test is what shows the code is broken now.
- **Applies to:** Bug-fix pull requests.
- **Exceptions:** none
- **Enforced by:** manual review
- **Evidence:** [django-trusts #382](https://github.com/django-trusts/django-trusts/pull/382) (closed). It rejected `'(1=1)'`, which nothing emits anymore.

## GEN-RULE-SHIPS-WITH-CHECK: a rule lands with its check

- **Rule:** Each new rule ships with an automated check and a test that fails when the violation comes back. A weekly scan only finds candidates.
- **Why:** A scan that files rules on a weekly pass drifts. The check is what makes the rule hold. The scan's job is to propose candidates.
- **Applies to:** Every new playbook entry.
- **Exceptions:** A note with no check stays in [candidates.md](candidates.md).
- **Enforced by:** manual review
- **Evidence:** none recorded

## GEN-COMMENTS-KEEP-WHY: keep comments that carry a rule

- **Rule:** Delete a comment only when it narrates the code, or when the pull request names the test that now enforces what the comment said. Rationale, constraints, and TODOs stay.
- **Why:** A comment that states a constraint is part of the rule until a test takes over.
- **Applies to:** Comment deletions.
- **Exceptions:** none
- **Enforced by:** manual review
- **Evidence:** [django-trusts-zero #65](https://github.com/django-trusts/django-trusts-zero/pull/65) cut real rules: the compiler owns the permission hop (`registration.py`), why membership does not open the group editor (`views.py`), why W342 is silenced (`tests/settings.py`), admin registration gating and AutoField keeping the 0001 keys (`apps.py`), and the anonymous-settlor TODO (`query.py`).

## GEN-ALLOWLIST-STRICT: do not bless a retiring module

- **Rule:** Keep public allowlists strict. Never bless a module the project is retiring.
- **Why:** An allowlist entry is a public promise.
- **Applies to:** Public allowlists.
- **Exceptions:** none
- **Enforced by:** manual review
- **Evidence:** [django-trusts-zero #64](https://github.com/django-trusts/django-trusts-zero/pull/64) allowlisted `trusts.utils`. [`scripts/check_public_core_api.py`](https://github.com/django-trusts/django-trusts-zero/blob/21c3a32737e7334996c1c546e6ee28361095d343/scripts/check_public_core_api.py) drops that module from the public allowlist.

## GEN-COMMIT-IDENTITY: commit as `<model nickname> For Thomas`

- **Rule:** For GitHub and GitLab, set repo-local `user.name` and `user.email` to match the identity assigned to your MCP connection. Use a name and email that both identify your model nickname (for example, Chat, Codex or Grok). Check the author and committer on your own commits.
- **Shared connections:** When the implementer and reviewer share an MCP connection, start every issue, pull request or merge request comment with your nickname and role. For example, “I am Chat, acting as PM for the Coolest project.”
- **Why:** The account alone cannot tell us who implemented a change, who reviewed it or who made a decision when agents share a connection.
- **Applies to:** Agents contributing through GitHub or GitLab.
- **Exceptions:** A host may set the committer automatically. Preserve the original author when applying someone else’s work.
- **Enforced by:** manual review
- **Evidence:** none recorded

## GEN-PR-BODY-PROOF: show layout and the statement delta

- **Rule:** Every pull request body includes a layout check and the statement delta. See [PY-LAYOUT](python.md#py-layout-public-surface-first) and [PY-STMT-BUDGET](python.md#py-stmt-budget-report-statement-growth).
- **Why:** Review needs the layout and the size change in the description.
- **Applies to:** Every pull request.
- **Exceptions:** none
- **Enforced by:** manual review
- **Evidence:** none recorded

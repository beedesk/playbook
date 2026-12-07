# General

## GEN-PR-PROCESS: drafts, merge commits, bots do not merge

- **Rule:** Bot pull requests stay drafts until Thomas says otherwise. History moves by merge commits only: no rebase, no force-push. Bots never merge. Several open pull requests at once is fine for now, because any one of them is easy to drop.
- **Why:** A draft can be discarded without rewriting shared history.
- **Applies to:** Every bot that opens a pull request.
- **Exceptions:** none
- **Enforced by:** manual review
- **Evidence:** none recorded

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
- **Evidence:** [django-trusts-zero #64](https://github.com/django-trusts/django-trusts-zero/pull/64) allowlisted `trusts.utils`, which Thomas wants off the top level.

## GEN-COMMIT-IDENTITY: commit as Grok For Thomas

- **Rule:** The git author and committer are `Grok For Thomas <thomasleaf+grok@gmail.com>`, set with repo-local `user.name` and `user.email`.
- **Why:** The environment default is `Cursor Agent <cursoragent@cursor.com>`. The author line has to name the bot Thomas runs.
- **Applies to:** Every commit a bot pushes.
- **Exceptions:** GitHub attributes `thomasleaf+grok@gmail.com` to the [grokforthomas](https://github.com/grokforthomas) account, so the commit page shows that user. The SSH key that signs the commit belongs to [cursoragent](https://github.com/cursoragent). GitHub verifies that key for author `Cursor Agent <cursoragent@cursor.com>` and reports `unknown_key` for this author, so the badge stays Unverified. The commit-msg hook appends `Co-authored-by: Grok Bot for Thomas <grokforthomas@users.noreply.github.com>`.
- **Enforced by:** manual review
- **Evidence:** [beedesk/playbook@e1fff8b](https://github.com/beedesk/playbook/commit/e1fff8bb4398c8aff40b91ffd5290fb3154216beb424c92b90c46102ca247d9c) (`unknown_key`, shown as grokforthomas, with the co-author trailer). The same key verifies for `Cursor Agent` on [django-trusts@f57a301](https://github.com/django-trusts/django-trusts/commit/f57a3016f470af57ecd151ea787222e79c2124fa).

## GEN-PR-BODY-PROOF: show layout and the statement delta

- **Rule:** Every pull request body includes a layout check and the statement delta. See [PY-LAYOUT](python.md#py-layout-public-surface-first) and [PY-STMT-BUDGET](python.md#py-stmt-budget-report-statement-growth).
- **Why:** Review needs the layout and the size change in the description.
- **Applies to:** Every pull request.
- **Exceptions:** none
- **Enforced by:** manual review
- **Evidence:** none recorded

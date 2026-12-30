# Feature work

## How we work

**Roles.** The PM and reviewer may be the same agent.
When separate, identify your role in handoffs.

- **PM** owns product intent, priorities and acceptance.
- **Implementer** owns the technical approach and delivery.
- **Reviewer** verifies the implementation against the assignment
  and may approve and merge when authorized.

When the reviewer lacks the original product context, the PM
revisits the result once implementation and review settle.
This may lead to another iteration.

The PM starts every feature issue or work item with the template below. Name the most important outcome and the first thing a reviewer should try. For a small task, a sentence and one acceptance check may be enough. Keep the four headings and omit unused fields.

**Keep the goal visible.** Implement the highest-priority user journey first. If the prototype defines the experience, compare the running feature against it early. Say which details must match and where the implementer has discretion.

**Define what must remain true.** Include the behavior, data guarantees and public contracts the change must preserve in the acceptance criteria. Leave room to replace internal mechanisms, especially during refactoring.

**Test the riskiest assumption early.** Find the smallest realistic test that could change the plan. For a downloader, demonstrate that a user can record a task, restart the app and repeat the download on a real site before investing in scheduling.

**Use two phases when useful.** In the execution plan, say what would demonstrate each phase.

1. **Happy path.** Get the primary user journey working end to end. Show it early. Record edge cases as you find them and keep moving unless they block the demonstration or violate a required guarantee.
2. **Correctness.** Cover the remaining acceptance criteria, including relevant failures, recovery and regressions. Verify what must remain true. A successful demonstration completes phase one only.

**Bias toward action.** Before coding, the implementer reads the goal, reference and acceptance checks together. Identify what needs clarification up front. Ask the PM early, grouping questions that could change the approach or the definition of success. Include a proposed default for each. Start work immediately and proceed as far as possible while answers are pending.

Make inexpensive, reversible decisions independently. When a decision matters, tell the PM what you recommend, what you are assuming and what you will do meanwhile. Continue under that assumption within your authority. **Silence is not approval, but also not a license to wait.**

If the estimate no longer fits, surface the new estimate and a cheaper option. If repeated fixes point to an earlier decision, use [ancestor re-evaluation](ancestor-re-evaluation.md) to reconsider it while independent work continues. Pause only the work that would cross an approval boundary, risk irreversible harm or commit substantial resources to an uncertain direction. Keep moving on independent work.

**First review.** Push commits to the feature branch as you go. Share early demos and questions on the issue or directly with the PM if there is no issue. To avoid repeated reviews of unfinished work, check the change against the acceptance criteria and run the relevant tests locally. Then open the pull request (PR) as **Ready for review** to start the first review.

**Experimental drafts.** If feasibility is uncertain, you may open a draft PR early. Reviewers begin the first review only when the implementer completes the same checks and marks the PR **Ready for review**.

**Re-review.** Push fixes as new commits on the same branch. When the fixes are ready, the implementer must post a PR comment explicitly requesting re-review, summarizing what changed and giving the new head SHA. Reviewers wait for that comment. Intermediate commits, CI results and progress updates do not trigger re-review. Review the changes since the last reviewed SHA and any behavior they affect.

**Review the goal first.** Report which acceptance checks pass, fail or remain unverified. Show the actual result. A passing test suite alone cannot demonstrate that a UI matches its prototype.

**Discovery does not authorize reprioritization.** Explain which acceptance criterion or required guarantee a blocker prevents. Log unrelated defects as linked follow-ups and continue the assignment. If new evidence calls the goal itself into question, ask the PM to revisit it. Record any agreed priority change and its reason before redirecting the work.

### Who maintains the issue

The PM normally maintains all four parts of the issue body. If someone else takes over that duty, name them in a comment so everyone knows who reconciles updates. Maintaining the record grants no additional decision authority.

- **Implementer:** Propose updates in comments. Report what works, what diverted the effort, what remains and the next useful step. Link evidence and flag changes to the forecast.
- **Reviewer:** Comment on acceptance gaps, blockers and suggested follow-ups. Explain the impact of each blocker.
- **PM:** Reconcile comments at meaningful handoffs, decisions and changes of direction. Keep the current state concise enough for a fresh worker to resume. Link detailed evidence and flag unresolved disagreements. Workers can continue authorized work without waiting for the PM to edit the issue.

Keep Part 1 stable. A forecast belongs in Part 3. Changing the agreed budget, goal, priorities or acceptance criteria requires an explicit decision by someone with authority. The PM can decide within delegated limits and takes decisions beyond those limits to the product owner.

Before the first revision, copy the full original Part 1 into Part 2, including the original estimate. On every revision, including after [ancestor re-evaluation](ancestor-re-evaluation.md), append what changed and why, who authorized it and the supporting link. Then update Part 1 in the same edit. Preserve the original and all earlier entries. A proposal remains open in Part 3 until decided.

For each [ancestor re-evaluation](ancestor-re-evaluation.md), the implementer and PM each post their assessment in a comment. The PM indexes both comments and the outcome in Part 4. Keep the detailed discussion in the comments so the next worker can scan the issue quickly.

## Issue template

Open this file on GitHub and press `y` to get a permalink. Replace `PLAYBOOK_COMMIT` below with the full commit ID from that URL when creating the issue.

```markdown
[Feature workflow](https://github.com/beedesk/playbook/blob/PLAYBOOK_COMMIT/workflows/feature.md#how-we-work)

# Part 1 — Current assignment

## Primary goal
What should the user be able to accomplish?

## Acceptance criteria, highest priority first
1. First user journey and observable result
2. Other required outcomes

## What must remain true
Which behaviors, guarantees and contracts must survive this change?

## Reference
Link the prototype, specification or example. What must match?
Where does the implementer have discretion?

## Execution priority
1. What should work first?
2. What depends on it?

## Scope and budget
In scope:
Agreed estimate:
Reassessment threshold:

## Review instructions
Check the primary goal first. Mark each criterion passed, failed or unverified.
Explain which defects block acceptance and why. Log other findings as linked
follow-ups without changing the current priority.

# Part 2 — Assignment history (append-only)

## Original assignment
Until the first revision, Part 1 is the original. Copy it here before editing it.

## Revision history
Date | previous wording → replacement | reason and impact | authorized by | decision link

# Part 3 — Current state

## Current status
Last updated by and when:
Phase and next meaningful step:
Remaining work and revised forecast:

## Progress against acceptance criteria
Use the criterion numbers from Part 1. What passed, failed or remains unverified?

## Diversions and discoveries
What took us away from the plan? Why? What did we learn and what did it cost?

## Explicitly deferred
Keep this list current. For each item, give the reason and a tracking link.

## Open questions
Who can decide? What default do we propose? What can proceed meanwhile?

## Completion evidence
Link a demonstration, screenshots or test results for each criterion.
List remaining discrepancies, blockers and follow-up issues.

# Part 4 — Ancestor re-evaluations

Use one row per question per re-evaluation round. Link directly to comments.
Keep the same question ID across rounds. Preserve earlier rows.

| Question | Round / date | Implementer | PM | Outcome / next test |
| --- | --- | --- | --- | --- |
| A. [decision to revisit] | 1 / [date] | [comment link] | [comment link] | [decision or next-test link] |
```

### Example — Books Register

Illustrative handoff. The estimates, decisions and progress below are examples.

#### Part 1 — Current assignment

**Primary goal.** Deliver a usable account register that closely matches the approved interactive prototype.

**Acceptance criteria, highest priority first**

- [ ] Visual layout, information density and hierarchy match the prototype at the same window size.
- [ ] A user can filter the register and inspect a transaction as demonstrated.
- [ ] The register displays the selected account’s actual transactions.
- [ ] Side-by-side screenshots show the prototype and running implementation. Each remaining discrepancy is documented.

**What must remain true.** Filtering preserves balances and account access boundaries.

**Reference.** Link the approved prototype. Its layout and interactions are authoritative. The implementer can choose the component structure.

**Execution priority.** Reproduce the register with representative rows first. Compare it with the prototype while changes are cheap. Connect real data, then repeat the same user journey.

**Scope and budget.** Allow 5 points for the register view and interactions. If the forecast exceeds 5 points, alert the PM with a revised estimate and a cheaper option. Continue independent work while the PM considers the trade-off.

**Review instructions.** Start with the side-by-side comparison. Verify filtering and transaction details against the selected account. Treat incorrect balances or exposure of another account’s restricted data as blockers. Link unrelated findings separately.

#### Part 2 — Assignment history

**Original assignment.** In a live issue, paste the entire original Part 1 here. In this example the original estimate and reassessment threshold were both 3 points.

**Revision 1.** The product owner raised the estimate and threshold from 3 to 5 points after the first comparison exposed a layout problem with long descriptions. The visual criteria stayed intact. Link the decision and comparison here.

#### Part 3 — Current state

**Status.** PM update after the first comparison. Happy path in progress. About 2 points remain. Next, connect the selected account and repeat the comparison.

**Progress.** Layout still fails on long rows. Filtering works on sample rows. Real account data and the final comparison remain unverified.

**Diversion.** Investigating a balance discrepancy took half a point. The sample rows had inconsistent totals. The implementer corrected the fixture and resumed the layout work.

**Explicitly deferred.** Link the separate report and matching requests here. Neither is needed to inspect a transaction.

**Open question.** Should long descriptions wrap? The implementer proposes truncating them in the list and showing the full text in details. Data integration can proceed while the PM decides.

**Completion evidence.** Link the first comparison now. Add the final screenshots, interaction recording and account checks as they become available.

#### Part 4 — Ancestor re-evaluations

Illustrative entries. Replace the comment labels with permalinks in a live issue.

| Question | Round / date | Implementer | PM | Outcome / next test |
| --- | --- | --- | --- | --- |
| A. Must each control handle unsaved edits separately? | 1 / Dec 24 | Reproduction comment | User journey comment | Test a second exit with the same unsaved memo. |
| A. Same question | 2 / Dec 25 | Second exit result | Scope assessment | Both exits lost edits. Reuse the draft guard. Acceptance criteria unchanged. |

# Feature work

## How we work

The PM starts every feature issue or work item with the template below. Name the most important outcome and the first thing a reviewer should try. For a small task, a sentence and one acceptance check may be enough. Omit unused fields.

**Keep the goal visible.** Implement the highest-priority user journey first. If the prototype defines the experience, compare the running feature against it early. Say which details must match and where the implementer has discretion.

**Define what must remain true.** Include the behavior, data guarantees and public contracts the change must preserve in the acceptance criteria. Leave room to replace internal mechanisms, especially during refactoring.

**Test the riskiest assumption early.** Find the smallest realistic test that could change the plan. For a downloader, demonstrate that a user can record a task, restart the app and repeat the download on a real site before investing in scheduling.

**Use two phases when useful.** In the execution plan, say what would demonstrate each phase.

1. **Happy path.** Get the primary user journey working end to end. Show it early. Record edge cases as you find them and keep moving unless they block the demonstration or violate a required guarantee.
2. **Correctness.** Cover the remaining acceptance criteria, including relevant failures, recovery and regressions. Verify what must remain true. A successful demonstration completes phase one only.

**Bias toward action.** Before coding, the implementer reads the goal, reference and acceptance checks together. Identify what needs clarification up front. Ask the PM early, grouping questions that could change the approach or the definition of success. Include a proposed default for each. Start work immediately and proceed as far as possible while answers are pending.

Make inexpensive, reversible decisions independently. When a decision matters, tell the PM what you recommend, what you are assuming and what you will do meanwhile. Continue under that assumption within your authority. **Silence is not approval, but also not a license to wait.**

If the estimate no longer fits, surface the new estimate and a cheaper option. Pause only the work that would cross an approval boundary, risk irreversible harm or commit substantial resources to an uncertain direction. Keep moving on independent work.

**Review the goal first.** Report which acceptance checks pass, fail or remain unverified. Show the actual result. A passing test suite alone cannot demonstrate that a UI matches its prototype.

**Discovery does not authorize reprioritization.** Explain which acceptance criterion or required guarantee a blocker prevents. Log unrelated defects as linked follow-ups and continue the assignment. If new evidence calls the goal itself into question, ask the PM to revisit it. Record any agreed priority change and its reason before redirecting the work.

## Issue template

Open this file on GitHub and press `y` to get a permalink. Replace `PLAYBOOK_COMMIT` below with the full commit ID from that URL when creating the issue.

```markdown
[Feature workflow](https://github.com/beedesk/playbook/blob/PLAYBOOK_COMMIT/workflows/feature.md#how-we-work)

## Primary goal
What should the user be able to accomplish?

## Acceptance criteria, highest priority first
- [ ] First user journey and observable result
- [ ] Other required outcomes

## Reference
Link the prototype, specification or example. What must match?
Where does the implementer have discretion?

## Execution priority
1. What should work first?
2. What depends on it?

## Explicitly deferred
What can wait even if discovered during implementation or review?

## Scope and budget
In scope:
Estimated size:
Reassessment threshold:

## Review instructions
Check the primary goal first. Mark each criterion passed, failed or unverified.
Explain which defects block acceptance and why. Log other findings as linked
follow-ups without changing the current priority.

## Completion evidence
Link a demonstration, screenshots or test results for each criterion.
List remaining discrepancies, blockers and follow-up issues.
```

### Example — Books Register

**Primary goal.** Deliver a usable account register that closely matches the approved interactive prototype.

**Acceptance criteria, highest priority first**

- [ ] Visual layout, information density and hierarchy match the prototype at the same window size.
- [ ] A user can filter the register and inspect a transaction as demonstrated.
- [ ] The register displays the selected account’s actual transactions.
- [ ] Side-by-side screenshots show the prototype and running implementation. Each remaining discrepancy is documented.

**Reference.** Link the approved prototype. Its layout and interactions are authoritative. The implementer can choose the component structure.

**Execution priority.** Reproduce the register with representative rows first. Compare it with the prototype while changes are cheap. Connect real data, then repeat the same user journey.

**Explicitly deferred.** Queue unrelated report improvements and new matching features separately.

**Scope and budget.** For illustration, estimate 3 points for the register view and interactions. If the forecast exceeds 3 points, alert the PM with a revised estimate and a cheaper option. Continue independent work while the PM considers the trade-off.

**Review instructions.** Start with the side-by-side comparison. Verify filtering and transaction details against the selected account. Treat incorrect balances or exposure of another account’s restricted data as blockers. Link unrelated findings separately.

**Completion evidence.** Attach the screenshots, a recording of the filter and inspection steps, and the results of checking the displayed rows against the account. Link any follow-up issues.

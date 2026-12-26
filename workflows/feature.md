# Feature work

## How we work

The PM starts every feature issue or work item with the template below. Name the most important outcome and the first thing a reviewer should try. For a small task, a sentence and one acceptance check may be enough. Omit unused fields.

**Keep the goal visible.** Implement the highest-priority user journey first. If the prototype defines the experience, compare the running feature against it early. Say which details must match and where the implementer has discretion.

**Bias toward action.** Make inexpensive, reversible decisions independently. When a decision matters, tell the PM what you recommend, what you are assuming and what you will do meanwhile. Continue under that assumption within your authority. **Silence is not approval, but also not a license to wait.**

If the estimate no longer fits, surface the new estimate and a cheaper option. Pause only the work that would cross an approval boundary, risk irreversible harm or commit substantial resources to an uncertain direction. Keep moving on independent work.

**Review the goal first.** Report which acceptance checks pass, fail or remain unverified. Show the actual result. A passing test suite alone cannot demonstrate that a UI matches its prototype.

Log new defects as linked follow-ups. Explain what each blocker prevents, including any safety or data integrity risk. If new evidence calls the goal itself into question, ask the PM to revisit it. Record any agreed priority change and its reason before redirecting the work.

## Issue template

Open this file on GitHub and press `y` to get a permalink. Replace `PLAYBOOK_COMMIT` below with the full commit ID from that URL when creating the issue.

```markdown
[Feature workflow](https://github.com/beedesk/playbook/blob/PLAYBOOK_COMMIT/workflows/feature.md#how-we-work)

## Primary goal
What should the user be able to accomplish?

## Acceptance criteria, highest priority first
- [ ] First user journey and observable result
- [ ] Other required outcomes

## Reference and scope
Which parts of the reference must match? What can wait?

## Execution
What comes first? What is the estimate and when should we reassess?

## Completion evidence
Link the demonstration, screenshots or test results for each criterion.
List remaining discrepancies, blockers and follow-up issues.
```

# Ancestor re-evaluation

> Given everything we have learned downstream, what would the project look like if we reopened an earlier decision and continued from there?

An ancestor is a choice the current work depends on. It might be an API, a division of work, an interpretation of a request or the goal itself. Trace the dependency back to the choice that explains the difficulty. A recent decision can be just as provisional as an old one.

## When to look back

Use the assignment’s reassessment threshold first. As a fallback, take a brief look back when implementation and review rounds exceed twice the original size in points. For a 3-point item, that means round 7. Count one implementation attempt and its feedback as one round, regardless of how many comments it generates. This is a rough reminder. Teams that estimate in hours or rounds can compare effort in the same units.

Look earlier if successive fixes move the same problem around, exceptions multiply, or the tests keep an internal design alive after its purpose has disappeared. A reviewer can raise the question even when all tests pass.

**The threshold triggers a question. It neither stops work nor increases the budget.** Keep making progress on useful, reversible work within the assignment. If the next step needs approval, isolate that step and continue elsewhere. Do not repeat the same review every round without new evidence.

## How to reconsider a decision

Start with a short comment. A full redesign is rarely needed to decide whether a closer look is worthwhile.

1. **Identify the assumption.** What have we been treating as fixed? Find the original decision and its reason. Separate a user requirement from an inference, a test expectation or an implementation choice.
2. **Carry the evidence forward.** What has the current path taught us? Which behavior, risks and commitments still matter? A safeguard may have value even if it has never fired.
3. **Sketch one alternative.** If we made that choice today, what would we do? Follow the consequences through dependent work. Identify what disappears, what needs rebuilding and what we can reuse. A failed split may call for recombining the work.
4. **Compare from today forward.** Weigh remaining effort, risk, reversibility, maintenance and human attention on both paths. Include migration and verification costs. If a small experiment could settle the question, state its limit and what result would change the decision.

Persistence can be justified while the current path yields useful evidence. Say what the next round should teach us. If both paths look poor, consider narrowing, deferring or retiring the goal.

## Who decides and what continues

Anyone can raise the question. The implementer can make reversible changes within delegated scope. The reviewer explains the consequence for the goal. The PM normally reconciles the evidence and records the decision. Changes beyond delegated authority go to the product owner.

Post the recommendation early and continue authorized work while waiting. **Silence is not approval, but also not a license to wait.** A proposed experiment does not by itself authorize extra spending or a change of goal.

Keep the open question and current forecast in the issue’s current state. Once decided, record the reason and decision link, even if the choice is to stay the course. Before revising the assignment, preserve the original in the middle history section. Append the previous and replacement decisions, impact and authorizer. Update the current assignment and flag affected downstream work for review. Preserve useful evidence from superseded attempts.

## Example — Django-trusts

Delegation exposed two special cases in a new registry API. We explored ways to fit them into the two methods we had just designed. The search looked thorough because it covered many downstream paths. It quietly treated both method signatures as fixed.

Reopening that assumption produced another option: add an `on=` argument to both methods. That made the public contract easier to explain, at the cost of another parameter. The useful comparison was how each design expressed the same permission cases and what callers would need to understand.

While that decision was open, the implementer could keep collecting permission examples and expected outcomes. Those examples would test either design.

## Suggested handoff comment

```markdown
I am [nickname], acting as [role].

Decision worth reopening and original reason:
New evidence and what must remain true:
Continue as planned vs. change course, including downstream costs:
Recommendation and smallest useful test:
Decision needed from whom, if any:
Work continuing meanwhile:
```

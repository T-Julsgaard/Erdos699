# Erdős Problem 699 research instructions

## Starting or resuming research

- At the start of every research session, run the external sweep in [external status](research/external-status.md) before choosing work. Check each listed source for 699 activity newer than the last sweep, record new results there with date and links, and move anything that closes or changes a case into the [Phase 1 record](research/phase-1.md) and [current progress](research/progress.md). Do not start a calculation that an outside source already settled.
- When the user asks to start or continue this research without naming a task, read [current progress](research/progress.md) first, then take the **Now** item in the [research queue](research/attack-plan.md#active-queue). Its entry gives the first calculation, the checkpoint and the stop rule.
- You may change the queue as evidence comes in, within its [rules](research/attack-plan.md#changing-the-queue): reorder or add items when a listed trigger applies, park instead of deleting, and log every change with its reason. Ask the user before changing the goal or the frontier, dropping an index, or announcing a result outside this repository.
- Use the [Phase 1 record](research/phase-1.md) to check the relevant results, source links, and known obstructions before reopening an approach. Read the sections the active item needs. The [queue decision](research/queue-decision.md) preserves the rationale for the original first-pass order.
- Keep the working statement precise. A counterexample is an admissible triple $1\le i<j\le n/2$ with no common prime divisor $p\ge i$. The threshold includes equality.
- When new evidence changes the best next action, update the active item or queue order and record the reason. Distinguish an algebraic proof, a reported proof, a replayed certificate, a bounded experiment, and an unresolved branch.

## Leaving a handoff

- Update [current progress](research/progress.md) before finishing a session that advances the research. Give the exact outcome, links to any proofs or experiments, and one concrete next action. For a failed approach, record the hypotheses and the specific obstruction so the next agent can use it.
- The baseline command is `node verification/check-foundations.mjs` from the repository root. Document the domain and replay instructions for any additional computation that supports a conclusion.
- Commit completed changes locally after the relevant checks. Stage only the task's files, preserve the existing Git author identity, and use the trailer `Co-authored-by: Codex <noreply@openai.com>`. Leave pushing to the user.

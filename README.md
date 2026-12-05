# Erdős Problem 699 research

Erdős and Szekeres ask whether every pair of binomial coefficients $\binom ni,\binom nj$ with $1\le i<j\le n/2$ shares a prime divisor $p\ge i$. The threshold includes equality. [Original paper][ES78] · [Problem and discussion][problem]

**Status on 1 December 2026.** The problem remains open. The strongest public proof claims leave $i\in\{3,4,5,6,8\}$. This frontier uses the computer-assisted closures at $i=7,9$ published after Chhoda's 7 October manuscript. At $i=4,5,6,8$, the available finiteness proof gives no computable stopping height. At $i=3$, even unconditional finiteness remains open. [Chhoda's release][Chhoda] · [Later proof and certificate guide][Plasma]

- [Start or resume research](research/progress.md) gives the current checkpoint, the first calculation to run, and the latest handoff. [Agent instructions](AGENTS.md) route general requests to that checkpoint.
- [Phase 1 research record](research/phase-1.md) gives the evidence, mathematical reductions, full residue lists, case-by-case obstacles, and recommended research order.
- [Research queue](research/attack-plan.md) gives the status of each index, the ranked work items with checkpoints and stop rules, and the rules agents follow when changing the queue.
- [Agent coordination](research/coordination/README.md) records who is working on each research question.
- [External status](research/external-status.md) logs outside work on the problem, checked at the start of each session.
- [Original queue decision](research/queue-decision.md) preserves the answer that set the first-pass order.
- [Independent check](verification/check-foundations.mjs) reproduces the two finite checks in Chhoda's large-index argument and checks the foundational identities at small sizes. Run `node verification/check-foundations.mjs` from the repository root.

For future work, record a claim with its exact quantifiers and threshold, source revision, dependencies, and verification level. A new search range, a global finiteness theorem, and a complete proof at a fixed index answer different questions. Record the exact obstruction when an approach fails so the next branch can reuse the result.

[ES78]: https://www.renyi.hu/~p_erdos/1978-46.pdf
[problem]: https://www.erdosproblems.com/forum/thread/699
[Chhoda]: https://zenodo.org/records/23217290
[Plasma]: https://erdosproblems.ai/wiki/research/erdos_699

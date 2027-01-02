# Choose evidence for each criterion

Ask: **What plausible wrong implementation could pass the obvious check?** Recommend the simplest strategy that rules it out. Explain the trade-off in plain language. Agree it alongside the rule; do not make the human design the tests or ask them to choose from a menu of techniques.

1. Name the starting state, action and expected effect, including forbidden effects. What independently establishes the right answer? Use a known identity, hand-calculated figure, trusted source, invariant or independently derived model. Never copy production logic into the verifier.
2. Choose the lowest public capability boundary that exposes the consequence. Add a real journey for wiring the lower boundary cannot establish. A private helper passing is not evidence that the application uses it.
3. Choose how to challenge the claim. Scope (module, API, end-to-end) and technique (examples, generation, faults) can combine. Specify the distinguishing conditions rather than the test framework or fixture design.
4. Name the environment and human review deadline under local policy. Say what isolated evidence cannot establish. Keep live credentials and production effects out of ordinary CI. Require authorization for live observation. A missing or blocked run is not a pass.

| If the concern is… | Consider… | What makes it convincing? |
|---|---|---|
| Exact boundary or policy | Examples on either side and exactly at the boundary | A control succeeds; a small change flips the result as required. |
| User journey or wiring | End-to-end through the real entry point | Observe persistent effects after a fresh read, not only a success message. |
| Many input or operation combinations | Property-based or stateful model tests | Express an independent invariant, generate meaningful variation and retain minimal failures. |
| Predictable relation between executions | Metamorphic checks | Change one input in a way that must preserve or predictably change the result. Add a known example to rule out constant answers. |
| Malformed inputs | Isolated fuzzing of a controlled boundary | Define safe rejection and absence of forbidden effects; lack of a crash alone is insufficient. |
| Interruption or ambiguous completion | Fault injection and recovery | Check durable state before and after retry, including absence of duplicate effects. |
| Races | Concurrent operations | State allowable final outcomes; sequential calls cannot demonstrate contention. |
| Authorization or privacy | Allowed and denied controls; independent inspection of affected outputs | Show who can see or change which data, including logs and stored information where relevant. |
| Financial correctness | Independent reconciliation | Compare actual content, totals and coverage with a trusted source, not a row count alone. |
| Experience and accessibility | Visual comparison and interaction | Compare approved states and sizes; exercise keyboard, focus and feedback. |
| Structural or operational guarantees | Static checks, artifact inspection or deployment observation | Include a forbidden case and an allowed one; test the shipped artifact when packaging matters. |

## Protect the meaning of the check

Keep consequential expectations, reference data, verification dependencies and enforcement under independent review. Implementers can propose changes, not approve their own exceptions. Ordinary mechanism tests stay near the implementation. A replacement implementation should retain the same acceptance scenarios and observations, even if the driver changes.

For consequential checks, identify a representative defect that should make the check fail. A human approves the strategy at design time, then reviews the actual runnable check when required. Trusted execution evidence identifies the candidate, environment, expected versus actual result and safe observations. Keep that evidence separate from the rule. Deferring a review under explicit policy does not waive required execution.

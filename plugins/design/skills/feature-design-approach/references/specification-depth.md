# How deep to go

**Would we reject a simpler solution solely because its mechanism differs?** If not, omit the mechanism. If yes, identify the guarantee, compatibility promise, approved dependency or other durable constraint that justifies it. Link its authority. A hypothesis about feasibility is not a requirement.

| Decide with the human when consequential | Leave open by default |
|---|---|
| Who can act, on which data, what they see and what must never be disclosed | Internal authorization helpers and call sequence |
| User-visible states, language, transitions, keyboard access, recovery and links to approved designs | Component internals, hooks, state management and private files |
| Identity, ownership, retention, deletion, consistency, compatibility and acceptable loss | Tables, indexes, caches, queries and transaction implementation |
| Effects of retries, partial failure, reordering and concurrent operations | Retry library, lock type, internal queues and helper boundaries |
| Stable contracts used by other systems and required architecture or dependency rules | Internal algorithms, representations and module decomposition |
| Evidence needed to distinguish success from a false positive | Test runner, fixture construction, driver and instrumentation code |

## Look for the consequential omission

Follow an action from entry to its last observable side effect. Ask what could be lost, exposed, duplicated or incorrectly reported as complete. Include likely failures and severe plausible ones. State what survives, what is withheld, whether a retry is safe and how the user or operator recovers. Do not invent a threshold, retention period, permission or irreversible side effect to make the draft look complete.

For UI, consult approved sources for relevant states, sizes and accessibility. A missing consequential state is a design gap, not permission to invent a component. For changes to stored data, agree continuity, migration safety, validation and what cannot be rolled back. Existing authorization, design-system, security and protected-change rules remain binding.

**Production signals belong with the outcome.** Distinguish technical success from business correctness. Agree what success and failure should reveal, what must be redacted, and who needs to act. Verify both the signal and absence of sensitive content. Reuse existing conventions. If no new signal is needed, explain how existing evidence suffices. Do not defer essential visibility to gardening.

## When architecture is actually the decision

Use settled application boundaries and dependency directions from the first affected change. If an unresolved shared contract, new dependency or irreversible choice blocks safe delivery, present the trade-off now and record it once in the project's architecture home. A narrow feasibility experiment may resolve uncertainty; report its limits. Do not design a platform around one case.

Use gardening for broader improvements that can wait. Evaluate newly agreed cross-cutting rules against existing work as well as future features. Never postpone a required security, correctness or release guarantee. Follow the repository's authorization rules for design and merge; design approval does not grant permission to edit protected controls.

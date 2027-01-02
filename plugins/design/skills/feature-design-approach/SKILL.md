---
name: feature-design-approach
description: "Use when designing a feature, drafting or revising a Spec or LLP (Linked Literate Programming), defining acceptance criteria, or choosing a verification strategy. Also applies to design for technical changes and refactors. Agree what must happen and how to prove it, not how to implement it."
---

# Design one feature and its proof

Work with the human on **one observable outcome**. A request to design is not permission to implement, open tickets, launch a coordinator or release. The deliverable is an agreed specification or a clearly marked draft with the next decision. For a small, unambiguous change, a few lines in the existing spec may suffice.

## Start with evidence

1. Read the applicable repository and directory instructions. Find the authoritative spec, relevant principles, approved designs, decisions and existing checks. Inspect current behaviour where it matters. Local rules govern approval, storage and delivery. A draft, a backlog item or the implementation alone does not establish intent.
2. If the project uses `llp/`, follow [Linked Literate Programming](references/linked-literate-programming.md) before drafting. Otherwise use the project's existing feature note or spec. Do not introduce LLPs, a new backlog or extra process by default.
3. Establish who needs what, what happens now, and what is out of scope. For a technical change name the improvement and what must remain unchanged. Separate a proposed solution from the underlying problem. Verify disputed technical assumptions with installed-version sources or official documentation. Name required tools or design sources only where needed. If required access is missing, report the blocker and wait for the human's answer on affected work; never invent evidence or silently substitute a tool.

## Work with the human

- Start with a brief synthesis of what is already settled and what still matters. Ask **one genuinely unresolved question at a time**. Use known facts before asking. If nothing is missing, draft rather than interview.
- When there is a trade-off, explain the consequence, recommend the simplest adequate option and give real alternatives. Challenge an assumption if evidence contradicts it. Stop affected design on an unresolved conflict, not unrelated work.
- Present each proposed rule **with** its scenarios, expected observations and verification strategy. A coherent group can be approved together. Record who agreed to what, when and why. Do not seek approval twice for a restatement. A newly discovered case with a different outcome is a new decision. Never infer approval from silence.

## Define the contract

Use [specification depth](references/specification-depth.md) to decide what belongs in the feature. Link existing architecture, dependency rules and approved experience rather than redesigning them. Include consequential failures, recovery, access, privacy, and how to tell in production whether the outcome actually occurred. Apply only what matters here.

Use [verification strategy](references/verification-strategy.md) for each criterion. Identify a plausible defect and the independent observation that would distinguish it from success. Agree the boundary, technique, environment and review priority with the human. Agents choose production and testing mechanics within that agreement. See [worked examples](references/examples.md) for a calibrated draft, a misleading check and a decision that needs a human.

## Stop and hand off

Stop when an implementer can choose a solution without inventing policy and an independent reviewer can tell whether it works without reading that solution. If two different implementations meet every approved outcome and constraint, the spec should normally admit both.

Return the spec location, scope, decision status and any single next blocker. Keep unapproved material visibly provisional. When asked to prepare a draft, do not promote it yourself. A design approval is neither approval of runnable checks nor evidence they passed nor authorization to release. Leave slicing, work assignment and PR sequencing to delivery. Do not turn the references into four more deliverables.

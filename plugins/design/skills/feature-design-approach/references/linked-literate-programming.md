# Designing with Linked Literate Programming

Follow the project's LLP conventions and [the LLP explainer](https://github.com/ccheever/llp/blob/main/llp/0000-linked-literate-programming.explainer.md). The acceptance format below is a project convention, not a requirement of LLP.

## Find the right home

Read `llp/AGENTS.md` if present, the root Explainer (`0000`), and the relevant specifications, principles, decisions and references. Check the project's working set and foundation if used. Membership or a symlink is not approval. Follow relevant references beyond the working set.

Update an existing Spec when the capability already has one. Otherwise choose a free, non-retired number after checking the project history and in-flight work. Use the local filename and header pattern, typically `NNNN-slug.spec.md`. Keep numbers and paths stable across status changes. Follow local navigation and relative-link conventions. Do not duplicate the file in multiple directories.

A Spec owns observable outcomes. Shared principles belong in their existing home. Link a separate RFC or decision only when a consequential choice deserves its own rationale. Leave implementation plans transient unless losing the sequence endangers coordination, operations or safety. Discovery notes, backlog gaps and execution evidence are not competing specifications.

## Compact starting shape

Adapt this to the repository. Omit irrelevant sections and replace placeholders. Never invent approval, authorship, dates or a requirement merely to fill a row.

```markdown
# LLP NNNN: <outcome>

**Type:** Spec
**Status:** Draft
**Systems:** <affected systems>
**Author:** <actual author>
**Date:** <YYYY-MM-DD>

## Outcome and limits
<Actor, change, exclusions and links to governing decisions or designs.>

## CAP-1
<Observable rule, failure behaviour, rationale and decision provenance.>

## Acceptance
| Rules | Scenario | Expected observation | Verification method | Environment | Human review due |
| --- | --- | --- | --- | --- | --- |
| [CAP-1](#cap-1) | <condition and action> | <observable result> | <boundary and distinguishing technique> | <where> | <agreed gate> |

## Operational evidence
<How to distinguish success and failure safely, or why existing signals suffice.>
```

Keep unanswered material questions visible in the draft. Cite every applicable stable rule ID per case. One rule can have several cases; split independently verifiable claims. Never repurpose an existing ID. Later checks reference the rule and scenario, e.g. `@ref LLP 0012#cap-1` plus a scenario description. Do not make the Spec depend on a particular test file or ticket.

## Preserve authority

- Distinguish `[observed]` behaviour, `[confirmed]` human decisions and `[inferred]` interpretations when recovering requirements. Cite evidence. Never promote an inference into a rule without confirmation.
- Follow local status authority. Typically `Draft` → optional `Review` → `Accepted` (approved design) → `Active` (current guidance). Resolve material questions and inferred claims before approval. Neither acceptance nor activation proves delivery. Preserve superseded history and indicate replacements.
- Update affected references when the agreement changes. Distinguish changed expectations from a rewrite of the same words. Keep executable-check approval and revision-specific run evidence outside the Spec unless the repository explicitly says otherwise.

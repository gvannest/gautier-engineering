# Calibration examples

Illustrations only. Never transfer their product policies, numbers, IDs or approval deadlines into a different feature.

## Session expiry

**Too vague:** Sessions should expire securely.

**Too prescriptive:** Introduce a timestamp column, update it in middleware and run a cleanup worker every minute.

**Right depth for an example policy:**

- `SESSION-1` — identity is withheld at 72 hours without user activity.
- `SESSION-2` — background refresh never counts as user activity.
- `SESSION-3` — identity is withheld at seven days from sign-in even with activity.

| Rules | Scenario | Expected observation | Verification method | Environment | Human review due |
|---|---|---|---|---|---|
| SESSION-1 | Return just before and exactly at the idle deadline | Only the earlier request establishes identity | Controlled time through the real application API. Use distinct equivalent sessions so the earlier request cannot extend the later one. | Isolated | Before release |
| SESSION-1, SESSION-2 | Background refresh versus genuine activity | At hour 72 only the genuinely active session remains usable | Compare browser journeys with the same starting state and elapsed time, varying only activity. Confirm with protected access. | Isolated | Before release |
| SESSION-3 | Continue genuine activity until the absolute deadline | Access succeeds just before seven days and fails at seven days | Exercise the real expiry path with controlled time and recent activity. Keep actual policy durations. | Isolated | Before release |

**Why not just check the sign-in screen?** The browser might hide the page while previously issued credentials still work. Check protected access with the original credentials. Do not prescribe a cookie format, library, time-control mechanism or database schema.

## A financial invariant

If a report totals all entries in a period regardless of ordering, compare a hand-calculated example with the reported total. Generate reordered versions of the same entries and require an unchanged total. The second check alone would accept a program that always returns zero. This is a reason to combine techniques, not a reason to use both everywhere.

## A decision that changes the design

Suppose a user can submit a request and the service can lose its response after the effect has happened. Existing designs cover success and validation errors but not retry. Check the existing contract first. If silent, explain the consequence and ask one question:

> A retry after a lost response could create a second record. I recommend that retrying the same submission return the original result. Should it instead be treated as a new submission?

If the human agrees, record the rule **with** the evidence: interrupt after the write, retry, and independently observe one durable record and the same result. If the proposed evidence was not part of the approval, seek agreement on that missing part only. Do not ask whether to use a lock or a particular database index.

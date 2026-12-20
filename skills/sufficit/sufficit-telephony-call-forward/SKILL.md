---
name: sufficit-telephony-call-forward
description: "Handle a Sufficit call-forward destination change (siga-me, troca de número, desvio de chamadas) for one verified customer. Trace the incoming line to the existing rule, preserve routing settings, and verify the result with a real inbound test call or a private handoff."
metadata:
  version: "1.0.0"
---

# Change a call-forward destination and test it

In Sufficit, **siga-me** is a call-forward application used inside an inbound
flow. A DID is the public number that callers dial. Its flow can reach the
rule directly, through a queue or IVR, or only during a time-condition branch.

## Identify the request and the rule

1. Use the verified customer context supplied by the session. Read the current
   conversation and treat the most recent clear customer instruction as the
   requested destination. Older requests, quoted messages, contact numbers
   and private suggestions are history. If the DDD, country, full number,
   customer or intended branch is ambiguous, resolve it before writing.
   When a reseller or contact asks on another business's behalf, verify the
   rule's owner and that the session is scoped to that owner. Route a request
   for a different context through the authorized human handoff.
2. Trace the requested DID and branch to the active rule ID. An authorized
   DID listing gives the immediate destination. Follow intermediate routing
   when needed. A similar rule name or matching old number alone is
   insufficient. If the rule serves other lines or branches, verify that the
   requested scope covers those uses. Ask one focused question if the line
   remains ambiguous.
3. Normalize the confirmed external number to E.164. Check the exact digits
   against the latest request. Stop on a known loop back to the incoming
   line or its routing flow. The new destination and the DID to dial for the
   test must be recorded separately.

## Apply and read back

1. In a Fleet customer session, require an open conversation that the agent
   owns, the validated customer context and write access. Discover the
   available Endpoints operations with the session's `catalog` and inspect the
   schema before using `invoke`. Require operations to read and update the
   existing call-forward rule in that context. If unavailable, use the
   configured private consultation with Rafael when allowed, or request the
   normal human handoff. The documented N1 DID destination setter changes a
   different resource. The agent must use its granted integrations.
2. Read the current rule with its ID and settings. Change only the destination
   on that rule. Preserve timeout, outbound Caller ID, the existing route
   representation, and all other fields and bindings. If the write requires a
   revision, use the revision just read. On an authorized operator surface
   without a revision check, reread before saving and stop if anything changed.
3. Reread the same rule and verify the exact destination, the unchanged
   settings, and the inbound flow's link to it. After a conflict, timeout or
   uncertain response, reconcile by reading first. If the requested state is
   already saved, continue with validation without a second write. If the
   rule cannot be verified, report the last confirmed state and escalate.

## Verify with one real inbound call

1. After configuration readback, use an authorized test origin to dial the
   original DID through the intended branch. Confirm that the branch is
   active at the test time or reachable through its normal IVR choice.
   If an after-hours branch is inactive, arrange a test in its active window.
   Keep schedules and other routing unchanged. A direct dial to the new
   mobile number checks reachability only.
2. Use a connected call tool only if it has permission and can originate
   this inbound test. Otherwise coordinate one call with the authorized human
   or tester and ask them to confirm where it rang and whether it connected.
   If the originate result is uncertain, check the call history or the
   tester's result before placing another call.
3. Correlate the originating leg and forwarded leg using the available call
   ID or linked ID, or match the exact time, DID and test origin/destination.
   Record time with timezone, masked destination and the observed outcome
   (rang, answered, busy, unanswered or failed). When the tester can confirm
   bidirectional audio, include that separately. A successful save, a
   runtime/dialplan probe, or an accepted originate request alone is
   insufficient evidence of delivery. If the test fails or evidence is
   incomplete, preserve the verified state and hand off the evidence.

In the customer reply, distinguish the verified configuration from the observed
test result and say what remains pending. A private handoff includes the
verified context, DID and branch, rule ID if known, latest authorized
destination, last confirmed state, and the exact missing permission, operation
or call evidence. Keep unrelated contact data and credentials out of the handoff.

For an authorized operator receiving that handoff, see
[Call-forward operator surfaces](references/operator-surfaces.md).

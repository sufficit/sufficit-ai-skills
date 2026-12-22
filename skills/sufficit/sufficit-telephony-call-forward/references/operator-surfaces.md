# Call-forward operator surfaces

The portal editor is under **Encaminhamento de Chamada**. Confirm the customer
selection and the saved rule ID before editing. Use the original inbound flow
to identify the rule. Use the portal diagnostic for configuration and runtime
checks, then use a test origin to place the call.

An authorized operator with Endpoints REST access can use these routes under
`/Telephony/CallForward`:

| Route | Use |
| --- | --- |
| `POST /Telephony/CallForward/Search` | Search active rules in the verified customer context. Read the full saved object. |
| `POST /Telephony/CallForward` | Upsert the existing object with its original nonempty rule ID and context. The caller needs `telephony.dialplan.update` for that context or manager access. The API accepts the full object and offers no compare-and-set. Alter only `destination`. An unexpected 201 is a reason to investigate before testing. |
| `GET /Telephony/CallForward/Check?callforwardid=…` | Read the persisted destination, timeout and Caller ID. |
| `GET /Telephony/CallForward/AsteriskProbe?callforwardid=…` | Verify the Asterisk route is present when that diagnostic is needed. |

For an E.164 destination, preserve the stored number form or the existing
canonical `sufficit-dial-e164,+<number>,1` form. The canonical route form requires
automatic Caller ID and a number outside the managed DID catalog. Preserve
`outbound_callerid` exactly, including its distinction between null (automatic),
empty (anonymous) and a fixed customer DID.

Check the session catalog for call-forward write and test-call capabilities.
The reviewed [Endpoints agent MCP catalog](https://github.com/sufficit/sufficit-endpoints/blob/main/docs/USAGE-mcp-telephony-agent-tools.md)
lists DID destination changes and other N1 operations. The administrator's
outbound checklist tests an outbound leg. To test the forwarding change, use an
authorized external origin and dial the DID that reaches the changed rule.

---
name: sufficit-provisioning
description: "Manage Sufficit phone provisioning by MAC, including device discovery, configuration delivery, remote commands and firmware evidence. Use for provisionamento de aparelhos, Intelbras, Grandstream, Cisco SEP and Linphone onboarding."
metadata:
  version: "1.0.0"
---

# Sufficit device provisioning

Match the exact MAC to the customer and linked extension before attributing a download. A matching model, public IP or nearby timestamp can belong to a different customer. Ask for the MAC when identification is ambiguous.

Use the scoped provisioning helper available to the agent. Read the [device guide](references/device-provisioning.md) for supported model settings, discovery and configuration delivery. Use [device commands and firmware](references/device-commands-and-firmware.md) for diagnostics, authorized changes and verification. Report configuration delivery, SIP registration and installed firmware separately, with their timestamps. A read-only diagnosis stays read-only.

For extension creation and SIP account preferences, use `sufficit-telephony-extensions`.

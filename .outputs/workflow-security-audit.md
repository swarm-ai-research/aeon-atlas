*Workflow audit — 2026-12-20*
WORKFLOW_AUDIT_NEW_CRITICAL — 1 new critical, 3 new high. Fixed 3 (patch) · Manual 4.
Top chain: messages.yml toJson(client_payload) single-quote breakout → RCE on the runner with GH_GLOBAL + all API secrets, reachable by any chat user via the relay.
PR: https://github.com/swarm-ai-research/aeon-atlas/pull/38

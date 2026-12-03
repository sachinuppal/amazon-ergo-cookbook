# Current Ergo setup status

Updated 3 December 2026. This record supersedes the approval-pending status in earlier guidebook/PDF/ZIP editions.

The owner completed the paid-plan upgrade. The supplied completion screenshot shows a **US$20 monthly spend limit** and **no early cost controls**. The AWS API now reports **PAID / ACTIVE**, with existing credits retained. Personal verification screens are excluded from the public giveaway.

A fresh Responses API probe using the chosen `amazon-ergo` profile and Sydney source Region still returned **HTTP 400: Operation not allowed**. Model availability continues to report `NOT_AUTHORIZED`; agreement, entitlement and Region availability report `AVAILABLE`. The upgrade is complete, but model invocation remains unresolved.

- Installed local profile: `ergo.config.toml`, model `global.amazon.ergo-1.0`, custom Bedrock Runtime Responses provider.
- Named-profile token wrapper and local preflight: passed.
- Helper tests: 11 passed.
- Post-upgrade evidence: [sanitized probe](benchmarks/2026-12-03/ergo-smoke-after-upgrade.json).
- Previous failures remain preserved separately.
- Ergo comparison experiments: not run; no output or quality score.
- Six GPT comparison runs: completed and preserved.
- Advanced Features: not activated by the assistant.

Do not infer an IAM fix, Region change or irreversible feature activation from this generic error. Any next retry should follow a meaningful change or specific new diagnostic evidence. A support draft exists locally but has not been sent. The v0.1.0 repository release includes refreshed Edition 1.2 guidebooks reflecting this state.

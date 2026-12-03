# Current Ergo setup status

Updated 3 December 2026. This record supersedes the approval-pending status in earlier guidebook/PDF/ZIP editions.

The owner completed the paid-plan upgrade. The supplied completion screenshot shows a **US$20 monthly spend limit** and **no early cost controls**. The AWS API now reports **PAID / ACTIVE**, with existing credits retained. Personal verification screens are excluded from the public giveaway.

A fresh Responses API probe using the chosen `amazon-ergo` profile and Sydney source Region still returned **HTTP 400: Operation not allowed**. Model availability continues to report `NOT_AUTHORIZED`; agreement, entitlement and Region availability report `AVAILABLE`. The upgrade is complete, but model invocation remains unresolved.

The next live Chrome check identified a second, explicit service gate: **“Activate advanced features to access this service.”** Applied Ergo global token quota `L-A0973153` is **0**, while the AWS default is **10,000,000 tokens/minute**. The activation review says it is irreversible, deletes spend limits, and transfers organization/security management to the owner. Specific approval is pending; no activation or new inference attempt was made. [Sanitized console and quota evidence](benchmarks/2026-12-03/aws-advanced-access-check.json).

- Installed local profile: `ergo.config.toml`, model `global.amazon.ergo-1.0`, custom Bedrock Runtime Responses provider.
- Named-profile token wrapper and local preflight: passed.
- Helper tests: 11 passed.
- Ergo benchmark runner: 7 offline tests passed; live benchmark execution remains blocked.
- Post-upgrade evidence: [sanitized probe](benchmarks/2026-12-03/ergo-smoke-after-upgrade.json).
- Previous failures remain preserved separately.
- Ergo comparison experiments: not run; no output or quality score.
- Six GPT comparison runs: completed and preserved.
- Advanced Features: not activated by the assistant.

The console establishes the advanced-features prerequisite; it does not prove activation will also resolve the zero quota. After an approved activation, recheck the service gate, authorization and quota, then make one bounded probe. If restrictions persist, use the prepared [support brief](benchmarks/2026-12-03/AWS-SUPPORT-BRIEF.md). It has not been sent. The original v0.1.0 release remains historical evidence; current source documents include the later diagnostic findings.

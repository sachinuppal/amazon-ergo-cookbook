# Current Ergo setup status

Updated 3 December 2026. This record supersedes the Advanced Features recommendation in v0.1.1 and earlier guidebook/PDF/ZIP editions.

The owner completed the paid-plan upgrade. The supplied completion screenshot shows a **US$20 monthly spend limit** and **no early cost controls**. The AWS API now reports **PAID / ACTIVE**, with existing credits retained. Personal verification screens are excluded from the public giveaway.

The earlier post-upgrade Responses API probe using the chosen `amazon-ergo` profile and Sydney source Region still returned **HTTP 400: Operation not allowed**. Model availability continues to report `NOT_AUTHORIZED`; agreement, entitlement and Region availability report `AVAILABLE`. The upgrade is complete, but model invocation remains unresolved.

Chrome previously displayed **“Activate advanced features to access this service.”** That observation is preserved in [the console record](benchmarks/2026-12-03/aws-advanced-access-check.json). However, AWS lists Bedrock among [supported services](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html) and permits Bedrock APIs that do not create resources in default-enabled commercial Regions in its [project Region guidance](https://docs.aws.amazon.com/accounts/latest/reference/project-regions.html). These service-level statements do not guarantee access to each model. The discrepancy needs AWS clarification; the console message alone does not establish that activation is required for Ergo inference.

- Installed local profile: `ergo.config.toml`, model `global.amazon.ergo-1.0`, custom Bedrock Runtime Responses provider.
- Named-profile token wrapper and local preflight: passed.
- Helper tests: 11 passed.
- Ergo benchmark runner: 7 offline tests passed; live benchmark execution remains blocked.
- Post-upgrade evidence: [sanitized probe](benchmarks/2026-12-03/ergo-smoke-after-upgrade.json).
- Previous failures remain preserved separately.
- Ergo comparison experiments: not run; no output or quality score.
- Six GPT comparison runs: completed and preserved.
- Advanced Features: not activated by the assistant.

At the user’s request, one fresh bounded test followed the documented Responses route without activation. It returned HTTP 400; the helper captured no error body. The separate reads confirmed PAID / ACTIVE, NOT_AUTHORIZED and applied quota 0. See [the new probe record](benchmarks/2026-12-03/ergo-smoke-documented-route.json) and [reproduction guide](docs/test-ergo.md). Earlier request bodies and errors remain historical evidence.

The next diagnostic step is to ask AWS to clarify this project’s Ergo authorization and quota, including the documentation/console discrepancy. The prepared [support brief](benchmarks/2026-12-03/AWS-SUPPORT-BRIEF.md) has not been sent. Advanced Features remains inactive; it is not a proven fix. Retry after an access or quota change, then run the three fixed experiments only if the smoke test passes.

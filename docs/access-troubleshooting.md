# AWS login works, but Ergo does not

Checked 3 December 2026. The current case study is **unresolved model access**, not a successful inference setup. [Current evidence](../SETUP-STATUS.md).

## Follow the failing gate

| Observation | Next check |
| --- | --- |
| AWS browser sign-in fails | Complete sign-in for the intended project; refresh the named profile |
| Login succeeds, but tools use the wrong project | Verify the named profile and MCP configuration privately |
| Bedrock console explicitly requires a paid plan | Review the real billing flow and spend controls; obtain the owner's billing authorization |
| Plan is Paid / Active, but inference fails | Inspect model availability and the exact API error; do not assume the plan change fixed access |
| Previously working requests suddenly fail | Check AWS Settings > Billing for spend status or a paused project |
| API probe succeeds, Codex fails | Compare client version, profile, endpoint, token Region and supported API |
| Codex answers but cannot act on local files | Verify the intended sandbox and tool permissions with a harmless local read |

The [AWS project workflow](../amazon-ergo-codex-kit/skill/amazon-ergo-setup/references/aws-project-setup.md) contains the commands, official sources and browser steps. Use the official AWS MCP tools where available. Never publish credential files, OAuth callback addresses or personal billing/verification screenshots.

## What happened in this project

1. Named-profile login and AWS MCP identity access succeeded.
2. Converse and Responses probes returned `Operation not allowed`.
3. Bedrock's console explicitly showed a paid-plan requirement.
4. The owner completed the upgrade with a US$20 monthly spend limit; the API confirmed PAID / ACTIVE.
5. One new Responses probe still returned HTTP 400 `Operation not allowed`. Availability remained `NOT_AUTHORIZED`, with agreement, entitlement and Region reported `AVAILABLE`.

The post-upgrade result is preserved in [the probe record](../benchmarks/2026-12-03/ergo-smoke-after-upgrade.json). There is no Ergo response to score. An IAM simulation that says allowed is not proof of runtime authorization.

## Next diagnostic step

Identify the remaining model-authorization or service prerequisite from specific new evidence. The [support brief](../benchmarks/2026-12-03/AWS-SUPPORT-BRIEF.md) is prepared and unsent. Do not repeatedly send the same request, substitute another project, broaden IAM permissions, or activate Advanced Features solely because a generic error occurred. Retry once after a meaningful change and preserve the earlier failure.

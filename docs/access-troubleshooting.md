# AWS login works, but Ergo does not

Checked 3 December 2026. The current case study is **unresolved model access**, not a successful inference setup. [Current evidence](../SETUP-STATUS.md).

## Follow the failing gate

| Observation | Next check |
| --- | --- |
| AWS browser sign-in fails | Complete sign-in for the intended project; refresh the named profile |
| Login succeeds, but tools use the wrong project | Verify the named profile and MCP configuration privately |
| Bedrock console explicitly requires a paid plan | Review the real billing flow and spend controls; obtain the owner's billing authorization |
| Plan is Paid / Active, but inference fails | Inspect model availability and the exact API error; do not assume the plan change fixed access |
| Paid console explicitly requires advanced features | Review irreversible activation, removed spend limits and management changes with the owner before proceeding |
| Applied model quota is zero despite a nonzero AWS default | Resolve explicit service prerequisites, then recheck; a persistent service-side restriction may require AWS Support |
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
6. A later live console check explicitly required advanced features. The applied global Ergo quota was 0, versus an AWS default of 10,000,000 tokens/minute. The activation review was inspected and left unsubmitted pending owner approval. [Recorded observations](../benchmarks/2026-12-03/aws-advanced-access-check.json).

The post-upgrade result is preserved in [the probe record](../benchmarks/2026-12-03/ergo-smoke-after-upgrade.json). There is no Ergo response to score. An IAM simulation that says allowed is not proof of runtime authorization.

## Next diagnostic step

The current console identifies an advanced-features prerequisite. This is a separate, irreversible transition that deletes spend limits and gives the owner organization/security administration. Review the [AWS activation documentation](https://docs.aws.amazon.com/accounts/latest/reference/activate-advanced-features.html) and obtain informed approval. After completion, recheck the console, model authorization and applied quota before a new bounded probe.

AWS's [invocation troubleshooting](https://repost.aws/knowledge-center/bedrock-invokemodel-api-error) explains that `Operation not allowed` and zero quotas can also reflect service-side restrictions requiring support. This is a possible additional blocker, not a confirmed diagnosis of a security restriction in this project. The [support brief](../benchmarks/2026-12-03/AWS-SUPPORT-BRIEF.md) is prepared and unsent. Do not repeatedly send the same request, substitute another project, or broaden IAM policies without evidence.

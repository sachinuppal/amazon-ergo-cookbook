# AWS project setup and access diagnosis

Checked 3 December 2026. Use these steps with the learner's own project and selected Region. UI labels, prices and restrictions can change. A failed setup is not an Ergo benchmark result.

## 1. Confirm the project before changing anything

Reuse the profile and preferences already chosen in the conversation. For this walkthrough the profile name is `amazon-ergo`, the selected Region is Sydney (`ap-southeast-2`), and guidance is medium. Those are examples, not credentials bundled with the download.

For the new AWS experience, confirm the Region in **AWS Settings > View all projects > Overview > Additional Info > Region**. If unavailable, inspect only the relevant named profile in `~/.aws/config`. Changing a CLI Region does not move the project's allowed Regional resources. Do not use a different profile merely because it has access.

## 2. Install Agent Toolkit and authenticate

Use the current [official setup instructions](https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/refs/heads/main/setup-instructions/setup.md). Copy the setup prompt from the AWS console's Agent Toolkit banner, include the selected Region and “The new AWS experience,” and give it to a working Codex session. Follow the setup branch for Codex; preserve existing MCP servers and config backups. Restart Codex when requested, then verify the AWS MCP tool can actually read the selected project's identity.

The toolkit's AWS MCP endpoint and skill catalog use `us-east-1`. This does not authorize creating project resources outside the selected Region. The verified profile variable for the MCP proxy is `AWS_MCP_PROXY_PROFILES`; check the current official setup file rather than guessing environment names.

Authenticate with a recent AWS CLI supporting login:

```sh
aws login --profile amazon-ergo --region ap-southeast-2
```

In the browser, select the intended project card. Complete any sign-in yourself. When AWS reports successful credential sharing, close the callback tab and return to Codex. Keep the OAuth callback address out of recordings. No access key needs to be pasted into chat.

Use the official AWS MCP tool for identity and plan checks when available. For a learner working directly in a terminal, the equivalent read-only checks are:

```sh
aws sts get-caller-identity --profile amazon-ergo --region ap-southeast-2
aws freetier get-account-plan-state --profile amazon-ergo --region ap-southeast-2
```

Confirm the identity privately. Do not put its account identifier, ARN, credential files or login URLs in a giveaway archive.

## 3. Diagnose the plan gate in Chrome

Open Amazon Bedrock in the selected project's console. In the recorded setup, AWS displayed **“Upgrade to paid plan to access this service.”** The API had only returned `400 Operation not allowed`; the console made the required next step visible.

If this exact gate appears, open **Upgrade to paid**, then review the actual flow in **AWS Settings > Billing**:

1. The observed page said there was no upfront upgrade fee, existing credits were retained, and usage would be billed monthly.
2. The observed minimum monthly spend limit was **US$20**, with a larger custom limit available. Select the minimum for a small experiment unless the owner chooses otherwise. This is a ceiling, not a US$20 subscription fee. Taxes are additional; review the current credits and tax explanation in the UI.
3. Review optional early cost controls. Pausing top cost drivers can interrupt apps; do not silently enable that for an existing project. The default email/in-console alerts were at 50%, 75% and 90% of the limit.
4. The final **Upgrade account** button explicitly accepts pay-as-you-go pricing. The assistant must obtain specific approval for this financial commitment before clicking it. If a payment method must be entered, let the owner complete private payment entry.
5. After approval and completion, verify a paid-plan success state and recheck plan state through the API. A selected spend limit or an open review page is not a completed upgrade.

Do not recommend **Activate advanced features** for this gate. It is a separate change with broader effects. Follow current AWS documentation and obtain informed approval only if a later, specific restriction actually requires it.

### When the paid console explicitly requires advanced features

In the later live check, the Bedrock dialog requested Advanced Features. This is an observed console restriction, not proof that activation is required for Ergo inference. AWS lists Bedrock in the [new-experience supported services](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html); its [Region policy](https://docs.aws.amazon.com/accounts/latest/reference/project-regions.html) allows Bedrock APIs that do not create resources in default-enabled commercial Regions. Model authorization and quotas remain separate checks. Ask AWS to clarify a conflict before recommending activation.

If AWS establishes that the intended capability requires activation and the owner chooses it, explain the [documented consequences](https://docs.aws.amazon.com/accounts/latest/reference/activate-advanced-features.html): activation is irreversible, deletes spend limits and transfers organization/security administration. Obtain informed authorization for that specific change. A general request to fix access is not consent to remove spending controls. The owner later completed activation. It removed the console gate, but the next probe still failed; it is not a demonstrated complete remedy.

In this case, applied quota `L-A0973153` (global Ergo tokens per minute) was **0**, although its AWS default was **10,000,000**. These are different values. AWS's [invocation troubleshooting](https://repost.aws/knowledge-center/bedrock-invokemodel-api-error) identifies service-side restrictions as a possible explanation for `Operation not allowed` and zero applied quotas. Prepare the quota, model authorization, error and documentation discrepancy for AWS Support; broadening IAM policies cannot be assumed to fix it. A support draft still needs the user's instruction before sending.

After an experience transition, reopen the intended project from AWS Settings and recheck identity, source Region, model access and quota. A stale console tab can still display the old gate. Do not assume the managed spend limit survives or that the old Free Tier plan API remains usable. Preserve source-specific errors and read current billing state separately when needed. The commercial Model access page is retired; consult the current [model-access documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html) instead of searching for an obsolete Modify model access button.

## 4. Check model access without guessing

Read the current [Ergo model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html) and [coding tools guide](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html). In Sydney the checked model was `amazon.ergo-1.0`, with an active `global.amazon.ergo-1.0` inference profile. The bare model is not an in-Region invocation route. Global routing can process outside the source Region; tell the learner what route is selected and respect their data restrictions.

Read `GetFoundationModelAvailability`, `GetInferenceProfile` and the project plan. Inspect relevant IAM and organization policies only when needed. IAM simulation alone cannot prove runtime access. AWS documents Bedrock inference exceptions to the general new-experience Region restrictions; do not infer that all cross-Region inference is blocked solely from a generic Region rule. Check the [project Region guidance](https://docs.aws.amazon.com/accounts/latest/reference/project-regions.html) and [managed policies](https://docs.aws.amazon.com/accounts/latest/reference/scps-and-rcps-for-projects.html).

If previously working requests suddenly fail, check **AWS Settings > Billing** for a paused project or spend limit. If there is no relevant state change, do not repeatedly resend billable requests. Preserve sanitized status, error code and request ID for diagnosis. Do not send a support message without the user's instruction.

## 5. Configure the separate Codex provider

From this skill's directory, use the selected Region:

```sh
python3 scripts/install_profile.py --region ap-southeast-2
```

This writes `ergo.config.toml` under `CODEX_HOME` or `~/.codex`, leaving the base config intact. It refuses conflicting content. It validates syntax, not whether the Region is offered to this project.

For named-profile login, install `uv` from its official source if needed. These commands resolve Python dependencies into uv's isolated environment; no secret is written to a file:

```sh
uv run --with boto3 --with 'botocore[crt]' --with aws-bedrock-token-generator python scripts/with_aws_login.py --aws-profile amazon-ergo --region ap-southeast-2 -- python scripts/preflight.py
uv run --with boto3 --with 'botocore[crt]' --with aws-bedrock-token-generator python scripts/with_aws_login.py --aws-profile amazon-ergo --region ap-southeast-2 -- python scripts/smoke_test.py --live
uv run --with boto3 --with 'botocore[crt]' --with aws-bedrock-token-generator python scripts/with_aws_login.py --aws-profile amazon-ergo --region ap-southeast-2 -- codex --profile ergo --sandbox read-only --ask-for-approval on-request
```

`botocore[crt]` is needed for the browser-login credential provider in the tested environment. The wrapper selects the named profile explicitly, derives a short-term regional token in memory, and gives it only to the child process. It does not print the token or change default provider settings. Do not run environment-dump commands as its child. Refresh an expired AWS login, then rerun the intended command. A running Codex process may need restarting after its token expires.

The first command performs local checks only, though the wrapper may refresh credentials. The second makes one bounded model request, requiring authorized AWS usage. The third opens the actual agent; its later turns are separate metered requests and are not constrained by the probe's output ceiling.

## 6. Verify, record, and stop at the actual boundary

Keep these outcomes separate:

| Gate | Evidence |
| --- | --- |
| Toolkit | AWS MCP identity read succeeds for the intended project |
| Plan | Paid plan observed when the console requires it |
| Model access | Direct Responses request completes with `ERGO_OK` |
| Codex route | Selected model and provider shown in client status/config |
| Agent tools | Harmless local file read and follow-up succeed |
| Coding task | Independent acceptance tests pass on actual generated files |

Retry after a relevant access change, or make one bounded verification if the user explicitly requests it; do not loop on unchanged failures. Keep earlier failures with dates. If the probe fails again, report the actual error rather than promising that an upgrade fixes every possible authorization issue.

For the three-model video comparison, reuse the fixed prompts and graders in `benchmarks/2026-12-03` in the cookbook giveaway. Use fresh sessions, identical user prompts, no repair feedback, and record model identifiers, reasoning setting, API/client, response, timing and usage. Disclose different system scaffolds or transports. Preserve failed generated artifacts; do not repair one model silently. Access failures stay “not run,” never a zero intelligence score.

## Observed state for this edition

The original project was authenticated and the AWS MCP worked. Both Converse and Responses returned `Operation not allowed`; model availability showed `NOT_AUTHORIZED` despite an allowing IAM simulation. Chrome then displayed the paid-plan gate. The owner then completed the upgrade with a US$20 monthly spend limit and no early cost controls. AWS reported PAID / ACTIVE, but one fresh Responses probe still returned HTTP 400 Operation not allowed and authorization remained NOT_AUTHORIZED. The upgrade is complete; successful Ergo generation remains unverified.

A subsequent console review requested Advanced Features while the API exposed a zero applied quota. Documentation did not establish that activation was necessary for every Ergo user. The owner later activated it; opening the same project again from AWS Settings refreshed the console and removed the service gate. A new bounded Responses probe still returned HTTP 400, with no captured error body, while authorization remained NOT_AUTHORIZED and quota remained 0. GetAccountPlanState returned ResourceNotFoundException (Missing data) after the transition; do not infer current plan or credit balances from the earlier result or this error.


## 7. Escalate persistent authorization and zero quota

Use this branch when the intended project's login works but actual invocation still fails and model authorization or quota is unresolved. Preserve the error code, request route and applied quota separately from the AWS default. A freshly generated API key inherits permissions; it does not grant model eligibility.

In the recorded case, an authorized request for 100,000 tokens/minute on quota `L-A0973153` was rejected: AWS required a value above the 10,000,000 default even though the applied value was zero. Do not request an arbitrary oversized quota to satisfy validation. Ask AWS to review eligibility and the zero allocation instead.

When Support API reads return `SubscriptionRequiredException`, the browser may still offer account/activation help under Basic Support. No premium support purchase is needed for the observed route:

1. Open the intended project's AWS Support console and inspect case history to avoid duplicates.
2. Describe the account/service-access issue. If the UI starts with an AI conversation, proceed to **Create a case**; an AI response is not a support-case submission.
3. Select **Account and billing → Account Activation → Bedrock Allowlisting**, when that category is offered. Select the available appropriate severity and Web contact. Do not invent company or use-case details for optional fields.
4. Include model and inference-profile IDs, source Region, API endpoint, sanitized error, activation history and the applied/default quota discrepancy. Include the intended project identifier only in the authenticated support case. Never attach a key, shell export containing a key, login callback address or personal screenshots.
5. Submit only when the user has authorized contacting AWS for this issue; reuse existing authorization and do not ask repeatedly. Verify the case ID and actual status on the resulting case page. Keep case identifiers private in public materials.
6. A submitted or Work in progress case is not access approval. After AWS identifies a concrete change or grants access, recheck model authorization and applied quota, then make one bounded smoke test. Start benchmarks only after successful inference.

On 3 December 2026 this route accepted a case under Basic Support, status Work in progress. The root cause and approval remain unresolved. Console labels can change; use the current form rather than assuming every project has the same options.

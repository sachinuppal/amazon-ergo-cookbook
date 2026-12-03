# Test Ergo through the documented Bedrock route

Checked 3 December 2026. This is a reproducible procedure, not a claim that the example project has model access. Start with one API request, verify Codex separately, then run the comparison tasks.

## 1. Use the intended project and endpoint

For this walkthrough: AWS profile `amazon-ergo`, selected Region `ap-southeast-2`, model `global.amazon.ergo-1.0`. Global routing can process outside Sydney; the project owner authorized that route. Use your own approved project and route.

AWS's [coding-tools guide](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html) documents a custom Codex provider using the Responses API at Bedrock Runtime. The settings used here are:

| Setting | Value |
| --- | --- |
| Base URL | `https://bedrock-runtime.ap-southeast-2.amazonaws.com/openai/v1` |
| Model | `global.amazon.ergo-1.0` |
| API | `responses` |
| Reasoning | `medium` |
| Probe output ceiling | 8,192 tokens, including reasoning |
| Hosted web search | Disabled |

The [model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html) lists supported source Regions and routes. Use an inference profile; the bare `amazon.ergo-1.0` ID is not directly invokable. No model server or cloud infrastructure needs deploying for this test.

## 2. Authenticate and validate locally

Prerequisites: Python 3.11+, `uv`, a recent AWS CLI with browser login, and the cloned cookbook. From the repository root:

```sh
aws login --profile amazon-ergo --region ap-southeast-2
python3 amazon-ergo-codex-kit/skill/amazon-ergo-setup/scripts/install_profile.py --region ap-southeast-2
python3 amazon-ergo-codex-kit/skill/amazon-ergo-setup/scripts/smoke_test.py
```

Skip login when the named session is already valid. Select your intended project in the browser. The installer creates a separate `ergo.config.toml` and stops if an existing file conflicts. The last command is a dry run: it does not prove network access or generate tokens.

## 3. Make one live request

After authorizing metered AWS inference, run from the repository root:

```sh
uv run --with boto3 --with 'botocore[crt]' --with aws-bedrock-token-generator \
  python amazon-ergo-codex-kit/skill/amazon-ergo-setup/scripts/with_aws_login.py \
  --aws-profile amazon-ergo --region ap-southeast-2 -- \
  python amazon-ergo-codex-kit/skill/amazon-ergo-setup/scripts/smoke_test.py --live
```

The wrapper derives a short-term token from that named profile and passes it in memory to the child. It does not print or save the token. The request asks for `ERGO_OK`, has no automatic retries, and is capped at 8,192 output tokens. That ceiling is not a target token count. Success requires both a completed response and the expected visible text; token usage is reported when available.

## 4. Verify the actual coding agent after the probe passes

Launch a recent Codex CLI with the same wrapper:

```sh
uv run --with boto3 --with 'botocore[crt]' --with aws-bedrock-token-generator \
  python amazon-ergo-codex-kit/skill/amazon-ergo-setup/scripts/with_aws_login.py \
  --aws-profile amazon-ergo --region ap-southeast-2 -- \
  codex --profile ergo --sandbox read-only --ask-for-approval on-request
```

Check `/status` for the effective model and provider. Ask Codex to read `amazon-ergo-codex-kit/demo/transactions.csv` and report its column names, then ask a follow-up about those columns. Confirm an actual file-read tool call occurred and compare its answer with the file. Agent turns are additional metered requests; the probe's output ceiling does not constrain them.

Then follow the [benchmark instructions](../benchmarks/2026-12-03/README.md) for the shopping cart, ledger and interface tasks. Preserve exact prompts and first outputs. Successful authentication or a smoke test alone is not a coding-quality result.

## Current observed result and stopping point

The earlier [post-activation probe record](../benchmarks/2026-12-03/ergo-smoke-after-activation.json) shows:

- Same intended project verified. The owner completed Advanced Features activation; a fresh console session removed the gate.
- The old plan API now returns ResourceNotFoundException (Missing data); earlier Paid / Active readings are historical.
- Ergo authorization `NOT_AUTHORIZED`; applied global token quota `0`.
- One documented-route request returned HTTP 400. The helper did not capture the error body, so this attempt's precise cause is not established.
- No model output or usable benchmark result, despite completed activation.

AWS lists Bedrock as a [supported new-experience service](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html), and [permits Bedrock APIs that do not create resources](https://docs.aws.amazon.com/accounts/latest/reference/project-regions.html) in default-enabled commercial Regions. These statements do not grant every model's authorization or quota. The earlier console message did not establish a universal requirement. In this project activation removed that message but the subsequent API test still failed.

The fresh console-key probe also failed with `400 Operation not allowed`. The small [quota request](../benchmarks/2026-12-03/QUOTA-REQUEST.md) was rejected against the default value. The [support narrative](../benchmarks/2026-12-03/AWS-SUPPORT-BRIEF.md) has now been submitted through **Account and billing → Account Activation → Bedrock Allowlisting**, with status Work in progress. See [sanitized evidence](../benchmarks/2026-12-03/ergo-smoke-console-key.json). Repeat one bounded smoke test after AWS resolves access or identifies a concrete configuration change. Do not score access failures as model quality.

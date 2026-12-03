# Verified setup reference

Checked 3 December 2026. CLI versions inspected: 0.144.6 and the app-bundled 0.173.0-alpha.4.1. Named-profile AWS login and toolkit access worked. Ergo probes failed and Chrome showed a paid-plan gate. See [the project setup reference](aws-project-setup.md) for the actual evidence and current pending boundary.

## Sources and decisions

- [AWS Ergo coding-tool setup](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html): direct Codex Responses route, IAM example, region variable, disabled hosted web search, model metadata warning, reasoning and output-limit requirements.
- [AWS Ergo model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html): supported source regions, inference profiles, pricing and API examples.
- [Bedrock API key creation](https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys-generate.html): console workflow; short-term keys inherit the creator's permissions, are region-bound, and expire with the console session or within 12 hours.
- [Codex advanced configuration](https://learn.chatgpt.com/docs/config-file/config-advanced): version 0.134.0 moved named profiles into separate `<name>.config.toml` files. Project configuration cannot supply provider authentication or provider definitions; use the user profile file.
- [Codex local skills](https://learn.chatgpt.com/docs/build-skills): user skills live in `~/.agents/skills`; repository skills in `.agents/skills`. CLI users can invoke `$amazon-ergo-setup`.
- [OpenAI Bedrock integration](https://learn.chatgpt.com/docs/amazon-bedrock): the built-in provider catalog documented there is for OpenAI models. It does not establish Ergo picker support.

The tutorial combines AWS's provider configuration with OpenAI's current named-profile mechanism. This configuration is locally checked. No successful live Ergo run is claimed until the actual probe and agent checks pass.

## Exact defaults

| Field | Value |
| --- | --- |
| Source region | `ap-southeast-2` |
| Model / inference profile | `global.amazon.ergo-1.0` |
| US-only alternative | `us.amazon.ergo-1.0` from a supported US source region |
| Custom provider ID | `bedrock-runtime` |
| Base URL | `https://bedrock-runtime.ap-southeast-2.amazonaws.com/openai/v1` |
| API | `responses` |
| Credential environment name | `AWS_BEARER_TOKEN_BEDROCK` |
| Region environment name | `AWS_REGION` |
| Reasoning | `medium` |
| Hosted web search | `disabled` |
| Context hint | `1048568` |

The bare ID `amazon.ergo-1.0` is not an invokable in-region model. Global routing may process outside the source region; an Indian source region is not an India-only routing guarantee. Check the current AWS region matrix when changing regions.

## Authentication choice

For the new AWS experience, prefer browser login to an explicit named profile and the in-memory wrapper in [the project setup reference](aws-project-setup.md). The following console-key method is an alternative.

## Private credential input

The commands below are run by the human in a private terminal with recording paused. Disable shell tracing first. The credential itself is never typed as part of a command.

macOS zsh:

```zsh
set +x
read -rs 'AWS_BEARER_TOKEN_BEDROCK?Bedrock API key: '
printf '\n'
export AWS_BEARER_TOKEN_BEDROCK
export AWS_REGION=ap-southeast-2
```

Linux or macOS Bash:

```bash
set +x
read -r -s -p 'Bedrock API key: ' AWS_BEARER_TOKEN_BEDROCK
printf '\n'
export AWS_BEARER_TOKEN_BEDROCK
export AWS_REGION=ap-southeast-2
```

PowerShell 7:

```powershell
$env:AWS_BEARER_TOKEN_BEDROCK = Read-Host 'Bedrock API key' -MaskInput
$env:AWS_REGION = 'ap-southeast-2'
```

For Windows PowerShell 5.1, use `Read-Host -AsSecureString` and convert only into the process environment, or move to PowerShell 7. Do not paste a plaintext key into a recorded command. Shell-local variables expire when that shell closes. Desktop applications may have a different environment; this CLI recipe does not establish desktop support.

## Troubleshooting

| Symptom | Next action |
| --- | --- |
| Profile ignored / old format | Check CLI version and separate `ergo.config.toml`; use `codex --profile ergo`. Do not use legacy `[profiles.ergo]` on current Codex. |
| Wrong model in `/status` | Inspect trusted project overrides, command-line overrides and the active profile. Explicit `--model global.amazon.ergo-1.0` can diagnose a model override. |
| Missing region | Export `AWS_REGION` in the launch shell and match it to the endpoint and token's region. |
| 401 / invalid or expired credential | Obtain a fresh Bedrock token and set it privately in the same shell. An OpenAI key is not a Bedrock key. |
| `400 Operation not allowed` | Inspect the Bedrock console and project plan. A paid-plan gate was observed in this setup; the generic API error alone is insufficient to assign that cause. |
| 403 AccessDenied | Check invocation rights on the token's principal, inference profile, model resources and organizational policies. Key creation rights alone do not prove invocation rights. |
| Invalid model / in-region unsupported | Use an inference profile and an AWS-supported source region. |
| 400 for reasoning | Keep reasoning enabled, e.g. `medium`; `none` is invalid for Ergo. |
| `web_search` rejected | Set `web_search = "disabled"`; do not launch with `--search`. |
| Empty / incomplete answer | For the API probe inspect `status`; use at least 8,192 output tokens. Increasing the limit can increase quota reservation and cost. Do not invent a Codex TOML token-limit key. |
| 429 | Inspect Bedrock quotas. Wait or reduce work; avoid repeated demo launches while throttled. |
| Model metadata warning | AWS says this warning can be ignored; still verify the route and a successful tool turn. |
| Tool command denied | Review the specific command and workspace permissions. Keep the sandbox; do not use bypass flags. |
| Profile file already differs | Installer stops. Compare files, back up the existing file, then apply only the intended changes. |

## Limits and rollback

The included Python probe is a single non-streaming Responses request, not a full agent test. It uses the region/model from the validated profile. The CLI test must separately prove local tool use and a follow-up turn.

To switch back, exit and run `codex` without `--profile ergo`. This returns to the user's existing base configuration. To undo the tutorial fully, remove only the profile and skill installed by this kit after checking their paths. Unset `AWS_BEARER_TOKEN_BEDROCK` and `AWS_REGION` (or restore a previous region); revoke a long-term demo key in AWS if one was created. Unsetting a local variable does not revoke a cloud credential.

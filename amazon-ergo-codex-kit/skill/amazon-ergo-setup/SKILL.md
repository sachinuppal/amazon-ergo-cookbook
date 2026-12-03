---
name: amazon-ergo-setup
description: Set up and troubleshoot Amazon Ergo in Codex through Agent Toolkit for AWS and Amazon Bedrock. Check the selected project, browser login, plan restrictions and model access, then configure a separate provider profile and verify inference and local tools. Use for Ergo setup or access failures, including the new AWS experience.
---

# Amazon Ergo in Codex CLI

Connect Codex CLI to Ergo using the AWS-documented Responses API route. This workflow includes AWS project prerequisites and local client setup; model weights and servers do not need deployment.

Resolve the paths below relative to this skill's directory, not the user's current working directory.

## Establish the route

Read [the setup reference](references/setup.md) before configuring a client. It contains the verified source links, version boundary, authentication choices, and known errors. Recheck those official pages if versions or availability have changed since 3 December 2026.

Inspect the operating system, shell, `codex --version`, `codex --help`, Git and Python availability. Inspect relevant project instructions and configuration without printing secrets. Respect an existing `CODEX_HOME`; otherwise use `~/.codex`. Reuse the user's chosen project, named AWS profile, selected Region and help level. If any are missing, ask only for those that cannot be established from the current context. Never substitute another signed-in project to make a test pass. The example uses `ap-southeast-2` with `global.amazon.ergo-1.0`; use each learner's actual selected Region, checked against the current model card.

## Establish AWS project access

Read [the AWS project workflow](references/aws-project-setup.md), especially its evidence boundaries and plan gate. If the official AWS MCP tools are available, search its `agent_skills` catalog and retrieve the matching Bedrock skill first. Prefer those tools for AWS reads. Use the user's requested browser for console work.

Set up Agent Toolkit from its official setup instructions when needed, preserving other providers and tools. Verify the named profile's identity and plan. Login success, model catalog visibility, IAM simulation and a green MCP connection each prove different things; none proves successful Ergo inference.

For a console message requiring a paid plan, inspect the upgrade review and spending controls. Get specific approval before accepting pay-as-you-go billing. Do not activate Advanced Features as a routine workaround. Keep a blocked setup report while approval or authentication is pending; continue independent local preparation.

If a paid project's console requests advanced features, compare the message with current supported-services and project Region documentation before recommending activation. Bedrock is listed as supported; service-level availability does not establish model entitlement or usable quota. Escalate a documentation/console conflict to AWS for clarification. Check applied model quotas as well as model availability. Do not infer that irreversible activation or broader IAM permissions fixes a zero quota.

If authorization and applied quota remain unresolved, use the support escalation branch in the project reference. Reuse the owner's existing authorization to contact AWS; verify submission rather than treating an AI chat or a saved draft as a case. A quota request or case creation does not prove model access.

Use the custom provider ID `bedrock-runtime` from AWS's Ergo guide. OpenAI's separately documented built-in `amazon-bedrock-runtime` picker lists OpenAI models; do not assume it exposes Ergo. The verified walkthrough is for the CLI. A desktop or IDE request needs separate compatibility verification.

## Prepare local configuration

Use [assets/ergo.config.toml](assets/ergo.config.toml). Codex 0.134.0 and newer load `ergo.config.toml` with `--profile ergo`; earlier versions require different profile handling. Prefer updating an older client using its existing installation method. Do not silently replace a working default model or overwrite a conflicting profile.

The helper `python3 scripts/install_profile.py --region ap-southeast-2` creates the separate profile, leaves identical content alone, and refuses to overwrite different content. Replace the example with the learner's selected Region. Review any conflict and make the smallest authorized edit, preserving a backup. Adapt `python3` to `py -3` on Windows.

Keep the inference profile ID, region in the endpoint, and `AWS_REGION` consistent. Keep `wire_api = "responses"`, reasoning `medium`, and `web_search = "disabled"`. Do not add guessed Codex output-token settings; the bounded API probe controls its own output limit.

## Establish credentials

Prefer the existing named profile authenticated through `aws login`. Use `scripts/with_aws_login.py` to derive a short-term Bedrock token in process memory and pass it only to the chosen child command. See the project reference for dependencies and commands. If the learner uses a console-generated short-term key instead, follow private entry in the setup reference. Explain that the credential principal needs Ergo invocation permission; [assets/ergo-invoke-policy.json](assets/ergo-invoke-policy.json) is a source-derived example, not a command to attach policies to arbitrary identities.

Never request a credential in chat, print it, or embed it in TOML, a prompt, a screenshot, or the giveaway. Direct the user to private terminal input as described in the reference. Do not read an existing key's value merely to confirm it exists. Do not attach IAM policies or create cloud resources unless that action is part of the user's request.

## Verify observable behavior

1. Run `python3 scripts/preflight.py`. Fix reported local issues. This check makes no network request and does not validate cloud permissions.
2. Explain that live inference is charged to AWS. If a live setup/test is authorized, run one `python3 scripts/smoke_test.py --live` with the user's environment. Without `--live`, the script only describes the request. It sends one Responses request with an 8,192-token output ceiling and no automatic retry. If credentials require manual entry, let the user execute the command in their private terminal.
3. Start `codex --profile ergo --sandbox read-only --ask-for-approval on-request`. Inspect `/status` for the selected provider and model. Request a short response, then a harmless local file read and a follow-up turn. A model's answer about its own identity is not routing evidence.
4. If the user wants a coding demo, launch a disposable project with `--sandbox workspace-write --ask-for-approval on-request`. When the companion kit is present, use its `demo/TASK.md`, sample CSV and acceptance tests. Otherwise choose a small standard-library task with a hand-checkable result, such as summing a fictional CSV. Inspect the actual files and independently check the result; do not count narrative claims as a pass.

On a failure, use the references' diagnosis tables. Inspect the status code and the effective nonsecret config. `Operation not allowed` is generic: check the actual console and project plan before assigning a cause. Stop repeated billable attempts when the same prerequisite remains unresolved. After a real change, or for an explicitly requested bounded verification, make one probe and preserve the previous failure. Never disable sandboxing or switch model providers just to hide an error.

## Handoff

Report the client version, profile path, region, inference profile, successful checks, unresolved checks, and exact launch command. Distinguish local validation from a live AWS test. Explain that omitting `--profile ergo` uses the normal base configuration, and unsetting the credential removes it from that shell; revoking a key requires AWS-side action.

# Set up Amazon Ergo with Codex

## A practical guide from first connection to a tested coding task

**Free companion guide | Prepared for Sachin Uppal | Edition 1.3**

**Reference date: 3 December 2026.** Main walkthrough: Codex CLI on macOS or Linux. Windows PowerShell instructions are included. The helpers require Python 3.11 or newer. The named profile format requires Codex CLI 0.134.0 or newer; the local client inspected for this edition was 0.144.6.

By the end, you will have a separate Ergo profile, a successful connection check, and a small Python tool that Ergo creates and tests. You will also know how to diagnose common failures and return to your normal Codex setup.

**The learning materials are free. Amazon Bedrock usage is charged to your AWS account.** This guide connects to a hosted model; no model weights or GPU server are needed for this route. Codex CLI runs on your computer and sends model requests to AWS. [1]

### Your route through this guide

1. Understand the connection and costs.
2. Install the local tools and open the kit.
3. Prepare AWS access and enter a credential privately.
4. Install the Ergo profile and verify the connection.
5. Run a coding demo and inspect real test results.
6. Install the reusable skill, troubleshoot and clean up.

**Evidence boundary:** AWS browser login and toolkit access have been verified. Real Ergo API probes failed with `Operation not allowed`; Chrome identified a paid-plan requirement. The owner subsequently completed the upgrade with a US$20 monthly spend limit. AWS now reports PAID / ACTIVE, but a fresh Responses probe still returned HTTP 400 Operation not allowed and model authorization remains NOT_AUTHORIZED. A later live console check explicitly required advanced features and the applied Ergo quota was zero. That irreversible activation removes spend limits; an informed owner decision is pending. No successful Ergo generation is claimed in this edition. The local helper tests use mocked responses. Record your own result using the final worksheet.

<!-- pagebreak -->

## 1. Understand the connection

The request travels from **your terminal -> Codex CLI -> Bedrock Runtime Responses API -> Amazon Ergo**. Codex provides the local coding tools and interaction loop; Ergo supplies the model responses. AWS handles the model endpoint, access and usage billing.

AWS explicitly documents the custom provider configuration used here. You do not need a LiteLLM proxy for this Codex CLI route. The provider ID in the template is `bedrock-runtime`. OpenAI separately documents a built-in provider named `amazon-bedrock-runtime` for its own Bedrock model catalog; that is not the configuration used in this guide. [1, 6]

### Make these choices once

| Choice | Tutorial default | Why it matters |
| --- | --- | --- |
| Client | Codex CLI | This is the Ergo integration AWS documents. |
| Model | `global.amazon.ergo-1.0` | Bedrock requires an inference profile ID. |
| Source region | `ap-southeast-2` | This recording's selected Region; confirm your own. |
| Reasoning | `medium` | Ergo requires reasoning; `none` is invalid. |
| Web search | Disabled | Hosted web-search tools are not supported on this route. |
| Profile | `ergo` | Keeps your normal Codex configuration selectable. |

For US-only cross-region inference, use `us.amazon.ergo-1.0` with a supported US source region. The base model ID `amazon.ergo-1.0` cannot be invoked directly. Global inference may route outside your source region. For example, choosing Mumbai as the source is not an India-only processing guarantee. Use the current AWS model card when your organization has a routing constraint. [2]

### What “working” means

The profile is selected, the API responds, Codex reads a local file, a follow-up turn works, and the coding demo passes independent tests. A friendly reply or a model claiming “I am Ergo” does not prove which provider processed the request. Check `/status`, the configured endpoint and the selected model.

<!-- pagebreak -->

## 2. Know the costs and prerequisites

At the reference date, AWS lists these standard on-demand rates per one million tokens. Recheck before filming or spending. [2]

| Inference profile | Input | Output | Cache read |
| --- | --- | --- | --- |
| Global | $1.00 | $3.00 | $0.03 |
| US | $1.10 | $3.30 | $0.033 |

As an illustration, 10,000 uncached input tokens plus 5,000 billed output tokens on the Global route cost `0.01 + 0.015 = $0.025`, before taxes or other services. This is arithmetic for that token volume, not a promised price for the tutorial. Agent turns can resend context and use reasoning tokens; use AWS's reported billing for actual cost.

The API probe permits up to 8,192 output tokens. At the Global rate that output portion would be about $0.0246 if fully used, plus input. Later Codex agent turns are separate requests and are not capped by the probe. An output limit is not an account-wide spending limit.

### Have these ready

- An AWS account and an IAM identity permitted to use Bedrock and invoke Ergo.
- A chosen supported AWS source region and sufficient model quota.
- A terminal, internet access, Git and a recent Codex CLI.
- Python 3.11+ for the kit helpers and the coding exercise.
- Node.js and npm if you use the npm installation method for Codex.
- A private place to enter credentials with screen recording paused.

The new-experience workflow uses a recent AWS CLI, browser login, and a token wrapper with boto3, botocore[crt] and aws-bedrock-token-generator. The console-key alternative and API probe use Python's standard library. Neither path needs a GPU server.

For an unfamiliar AWS account, confirm a small practice budget before experimenting. If you configure an AWS budget alert, treat it as a notification rather than an instant hard stop. Keep the first run small and review usage afterward.

<!-- pagebreak -->

## 3. Install tools and open the kit

Download and extract the giveaway ZIP. Open a terminal in the extracted `amazon-ergo-codex-kit` directory. Keep the whole directory structure intact. Commands below assume this working directory unless a step explicitly changes it.

**Prefer Codex-assisted setup?** After checking the tools, install the skill using chapter 10 and paste Prompt 1 into an already working Codex session. It can prepare the local profile for you. Return to chapter 4 for your own AWS access and private credential entry. The remaining chapters also work as a fully manual path.

Check the installed tools:

```bash
node --version
npm --version
git --version
python3 --version
codex --version
```

If Codex is missing and npm is available, AWS documents:

```bash
npm i -g @openai/codex
codex --version
codex --help
```

Install missing Node.js, Git or Python from their official download pages listed in Sources. Use Python 3.11+ for these helpers. If an npm global install is denied, repair your normal Node installation or use a user-level version manager; do not blindly add `sudo` to the tutorial command.

### Already using Codex?

Keep your existing configuration. This kit creates only `ergo.config.toml` under the active Codex home. It does not replace `config.toml` or remove your ChatGPT sign-in. When `CODEX_HOME` is set, the helpers use that location; otherwise they use `~/.codex`.

Current Codex loads profiles from separate files. From version 0.134.0 onward, the old `[profiles.ergo]` table is not the named-profile mechanism. Update an older client using the same installation method you originally chose, or follow that older version's documentation rather than mixing examples. [4]

### Windows note

Run the version checks in PowerShell. Use `py -3 --version` and replace each `python3` command with `py -3`. Install Python 3.11+ if needed. The private-entry example later requires PowerShell 7 for `-MaskInput`. The Windows commands are provided for adaptation; this edition's local checks ran on macOS.

**Checkpoint:** `codex --help` exposes `--profile`, and your Python version is at least 3.11.

<!-- pagebreak -->

## 4. Prepare AWS access

Sign in to the intended AWS project and open Amazon Bedrock in its selected Region. This recording uses **Asia Pacific (Sydney), `ap-southeast-2`**. Confirm your own Region in AWS Settings > View all projects > Overview > Additional Info > Region; do not change project resource Regions just to match a tutorial. Check the current model documentation and quota. [1, 2]

### New AWS experience: toolkit, login and paid-plan gate

Use the AWS console's **Copy agent prompt** banner to set up Agent Toolkit for AWS in a working Codex session. Include your selected Region and “The new AWS experience.” Choose a named profile, such as `amazon-ergo`, and preserve that choice. Restart Codex when prompted, then check that AWS MCP can read the intended project's identity.

Authenticate through the browser:

```sh
aws login --profile amazon-ergo --region ap-southeast-2
```

Choose your project card on the AWS sign-in page. When credential sharing succeeds, return to Codex. Keep the callback URL, credentials and personal project details out of the video. A successful login proves authentication; it does not prove model access.

In this setup, Bedrock displayed **“Upgrade to paid plan to access this service.”** Its API error alone was the generic `Operation not allowed`. If the console shows this gate, use AWS Settings > Billing > Upgrade and review the current terms. The observed flow retained credits, had no upfront upgrade fee, and offered a minimum **US$20 monthly spend limit before tax**. That limit is not a subscription fee. Optional controls can pause resources; review their effect before enabling them.

The final **Upgrade account** button accepts monthly pay-as-you-go billing. Approve that specific commitment before an assistant clicks it, and enter any required payment details privately. Verify the resulting plan state before retrying one small inference request. Do not activate Advanced Features for this gate; it is a separate change.

If a later paid-plan console explicitly requires advanced features, review that separate activation carefully. The observed flow deletes spend limits, transfers organization/security management and cannot be reversed. Get informed owner approval before submitting it. Recheck authorization and the applied quota afterward; activation is not proof of successful inference. See the [AWS activation documentation](https://docs.aws.amazon.com/accounts/latest/reference/activate-advanced-features.html).

The reusable skill includes the complete decision path in `references/aws-project-setup.md`. A paid-plan review page is not proof of a completed upgrade, and an upgrade is not proof that all model authorization issues are fixed.

<!-- pagebreak -->

### Invocation permission

The identity behind the key needs `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` for the relevant inference profile and foundation model resources. The kit includes AWS's Ergo-specific example in:

`skill/amazon-ergo-setup/assets/ergo-invoke-policy.json`

For a short-term key, those permissions must be attached to the principal that generates it. For a long-term key, check the associated IAM user. In a managed company account, give the policy example to the AWS administrator. An explicit organizational deny can still block a call even when an identity policy allows it. Creating a key successfully does not prove inference permission.

Do not attach broad administrator access just to get the demonstration working. The included policy is a reviewable invocation example; it does not create a user or grant you permission to change company access policies.

### Preferred: use the authenticated named profile

After installing the separate Ergo profile in chapter 6, the token wrapper can derive a short-term credential in memory. From the kit root, set a convenience path and run the checks:

```sh
ERGO_SCRIPTS=skill/amazon-ergo-setup/scripts
uv run --with boto3 --with 'botocore[crt]' \
  --with aws-bedrock-token-generator \
  python "$ERGO_SCRIPTS/with_aws_login.py" \
  --aws-profile amazon-ergo --region ap-southeast-2 -- \
  python "$ERGO_SCRIPTS/preflight.py"
```

Use the same wrapper command with `python "$ERGO_SCRIPTS/smoke_test.py" --live` as the child command for one authorized API probe. For the agent session, use `codex --profile ergo --sandbox read-only --ask-for-approval on-request` as the child command. The wrapper gives the token only to that child process; it never writes it to the profile. See the skill reference for complete copyable commands and the dry-run option. Skip chapter 5 when using this path.

Install uv from its official source if needed. The isolated dependencies include `botocore[crt]`, which the tested AWS browser-login credential provider needs. An expired login must be refreshed; a running Codex session may need restarting after its token expires.

### Alternative: generate a key in the console

1. In Bedrock's navigation, open **API keys**.
2. For a short recording, choose **Short-term API keys**, then **Generate short-term API keys**.
3. Generate it in `ap-southeast-2`. A short-term key is region-bound and expires with the console session, no later than 12 hours. [3]
4. Pause recording before revealing or copying it. Enter it using the next chapter's hidden-input command.

If you choose a long-term key instead, select an expiration and review the permissions on its associated IAM user. Revoke that demo key after use. AWS recommends limiting long-term API keys to exploration and using short-term credentials for more demanding applications. [3]

<!-- pagebreak -->

## 5. Enter the credential privately

Keep using the same terminal for entry, checks and launching Codex. Pause recording first. These commands hide typed input; the value is stored only in the current process environment and its child processes.

### macOS zsh

```zsh
set +x
read -rs 'AWS_BEARER_TOKEN_BEDROCK?Bedrock API key: '
printf '\n'
export AWS_BEARER_TOKEN_BEDROCK
export AWS_REGION=ap-southeast-2
```

### Bash on Linux or macOS

```bash
set +x
read -r -s -p 'Bedrock API key: ' AWS_BEARER_TOKEN_BEDROCK
printf '\n'
export AWS_BEARER_TOKEN_BEDROCK
export AWS_REGION=ap-southeast-2
```

### PowerShell 7 on Windows

```powershell
$env:AWS_BEARER_TOKEN_BEDROCK = Read-Host 'Bedrock API key' -MaskInput
$env:AWS_REGION = 'ap-southeast-2'
```

Run the preflight later to check only whether the variable is present. Do not use `echo`, `printenv`, shell tracing or an environment dump to verify the secret. Do not save the key in shell startup files for the recording.

If you close the terminal or open a new one, repeat private entry. A desktop app launched from the Dock or Start menu may not inherit terminal variables. This recipe launches the CLI from the credential-bearing terminal; it does not claim that the desktop Ergo model picker has been tested.

**Checkpoint:** the credential variable is set, and `AWS_REGION` matches both the token's region and the endpoint you will use. Resume recording only after closing the key display and clipboard panels.

<!-- pagebreak -->

## 6. Install a separate Ergo profile

From the kit root, run:

```bash
python3 skill/amazon-ergo-setup/scripts/install_profile.py \
  --region ap-southeast-2
```

The installer creates `~/.codex/ergo.config.toml`, or uses your configured `CODEX_HOME`. It leaves an identical existing profile alone and refuses to overwrite a different file. If there is a conflict, compare and back up your existing profile before editing it.

The supplied file contains:

```toml
model = "global.amazon.ergo-1.0"
model_provider = "bedrock-runtime"
model_reasoning_effort = "medium"
model_context_window = 1048568
web_search = "disabled"

[model_providers.bedrock-runtime]
name = "Amazon Bedrock"
base_url = "https://bedrock-runtime.ap-southeast-2.amazonaws.com/openai/v1"
env_key = "AWS_BEARER_TOKEN_BEDROCK"
wire_api = "responses"
```

These provider settings follow AWS's Ergo guide; the separate named profile follows current Codex documentation. [1, 4] The credential line contains a variable name, not the credential itself.

When editing TOML, keep the model settings before the provider table. Fields after `[model_providers.bedrock-runtime]` belong to that table until another table begins. Do not paste this whole block into the middle of an existing unrelated table.

Do not put provider definitions only in project `.codex/config.toml`: current Codex restricts provider/authentication settings in project configuration. The user profile file is the appropriate location. [4]

**Checkpoint:** the installer prints its exact destination, and the file contains no secret. You can select it with `codex --profile ergo`.

<!-- pagebreak -->

## 7. Run the local and API checks

Start with the non-billable local check:

```bash
python3 skill/amazon-ergo-setup/scripts/preflight.py
```

It checks the client version, Git, the profile, region alignment and credential presence. It does not inspect the credential value, authenticate with AWS or prove that you have model access. Resolve every `FAIL` before continuing.

Preview the API check without sending a request:

```bash
python3 skill/amazon-ergo-setup/scripts/smoke_test.py
```

The output should identify the Ergo inference profile, Bedrock endpoint and a dry-run message. Now choose to make one billable AWS request:

```bash
python3 skill/amazon-ergo-setup/scripts/smoke_test.py --live
```

The helper reads the installed profile and sends a Responses API request asking for `ERGO_OK`. It uses an 8,192-token output ceiling, a 60-second network timeout and no automatic retry. A successful result says the response completed and matched the expected text, and reports any token counts AWS returned.

**Pass condition:** a completed response and exact marker match. **Failure condition:** an HTTP error, incomplete response or unexpected text. Follow the troubleshooting chapter. A timeout does not establish that AWS did no work; check before repeating the request.

This checks a direct API call, not the full Codex interaction loop. It also does not impose a spending ceiling on future sessions. The next chapter verifies the client route and local tools.

<!-- pagebreak -->

## 8. Verify Codex and a follow-up turn

Create a disposable demo workspace outside the giveaway directory. From the kit root on macOS/Linux:

```bash
mkdir -p ../ergo-demo
cp demo/TASK.md demo/transactions.csv demo/test_acceptance.py ../ergo-demo/
cd ../ergo-demo
git init
codex --profile ergo --sandbox read-only --ask-for-approval on-request
```

Use a new folder name if `../ergo-demo` already contains your work. On PowerShell, use `New-Item -ItemType Directory -Path ..\ergo-demo` and `Copy-Item demo\* ..\ergo-demo\`, then `Set-Location ..\ergo-demo` and the same Git/Codex commands.

Inside Codex, open `/status`. Confirm the model is `global.amazon.ergo-1.0` and the provider corresponds to the custom `bedrock-runtime` entry named Amazon Bedrock. Check the profile when the UI exposes it. If a project or command-line override changes the model, resolve that before calling the setup successful.

Send:

```text
Reply with exactly ERGO_OK.
```

Then, as a separate follow-up turn, send:

```text
Read TASK.md in this folder using a local file tool.
State the sample transaction count and total specified there.
Do not modify files or access the network.
```

Inspect the actual tool action and answer: the sample specifies **six transactions and a total of 80.00**. This verifies a local read and multi-turn continuation. A metadata-not-found warning can appear for Ergo; AWS says that warning can be ignored, but it does not excuse a failed request. [1]

Exit the session. Your next session will allow workspace edits for the coding demonstration.

<!-- pagebreak -->

## 9. Have Ergo build something you can verify

Still in the disposable `ergo-demo` folder, launch:

```bash
codex --profile ergo --sandbox workspace-write --ask-for-approval on-request
```

Paste Prompt 3 from `prompts.txt`, or use:

```text
Implement expenses.py as specified in TASK.md using only the
Python standard library. Keep the CSV and acceptance tests unchanged.
Run the acceptance tests, fix implementation failures, and generate
summary.json. Inspect the JSON and report the actual results.
Do not install packages or access the network.
```

Ergo should read the task and data, create the Python program, run the tests and produce the summary. Approve a specific command when the client asks and it fits this task. Keep the standard sandbox; no bypass flag is required.

After the agent finishes, independently run:

```bash
python3 -m unittest -v test_acceptance.py
python3 expenses.py transactions.csv --output summary.json
python3 -m json.tool summary.json
git status --short
```

The expected JSON values are:

```json
{
  "transaction_count": 6,
  "totals_by_category": {"Food": 25, "Travel": 25, "Software": 30},
  "total": 80
}
```

JSON key order and numeric formatting such as `25.0` may differ. The test file checks the sample, decimal addition, empty input, invalid amounts and missing fields. The starter intentionally has no `expenses.py`; its tests fail until the task is implemented.

**Checkpoint:** all five test methods pass, the summary matches, and the task, CSV and acceptance tests remain unchanged. If the implementation fails, ask Ergo to fix the implementation using the test failure. Preserve a real failure/recovery clip if one occurs during recording.

<!-- pagebreak -->

## 10. Install and use the reusable skill

The skill is a reusable setup workflow for an already functioning Codex session. It is not an installer for the model or a substitute for AWS access. You can follow the manual steps without a working setup assistant.

Copy the entire `skill/amazon-ergo-setup` directory into `~/.agents/skills/amazon-ergo-setup`. For project-only use, put it in that project's `.agents/skills/amazon-ergo-setup`. These are the current documented local skill locations. [5]

On macOS/Linux, from the kit root:

```bash
mkdir -p "$HOME/.agents/skills"
```

If `~/.agents/skills/amazon-ergo-setup` does not already exist:

```bash
cp -R skill/amazon-ergo-setup "$HOME/.agents/skills/"
```

On Windows, create `$HOME\.agents\skills` and copy the same whole directory there using File Explorer or `Copy-Item -Recurse`. If the destination already exists, compare it and preserve your version rather than overwriting it blindly.

In Codex CLI, type `$amazon-ergo-setup`, or use `/skills` to select it. If it does not appear, restart the client and verify the uppercase filename `SKILL.md` and its parent folder. Do not rename it `skill.md` on a case-sensitive filesystem.

Use Prompt 1 to have an existing Codex session prepare the connection. It requests local preparation and pauses before a live billable request. Use Prompt 4 to diagnose failures and Prompt 5 to undo tutorial setup.

The skill includes a short reference, copyable provider and IAM examples, and the three helper commands. None of those files contains a private key. It keeps setup decisions separate from whichever model powers the assistant doing the setup.

<!-- pagebreak -->

## 11. Troubleshoot the first failing stage

| Symptom | What to check or change |
| --- | --- |
| `codex` command missing | Install Codex or fix terminal PATH; reopen the terminal if the installer changed it. |
| Python rejects `tomllib` | Use Python 3.11+; check which interpreter `python3` or `py -3` selects. |
| Profile ignored | Check client version, filename, active Codex home and `--profile ergo`. Current versions use a separate file. |
| Installer refuses overwrite | Compare the existing profile with the supplied template and back it up before editing. |
| Preflight says credential missing | Re-enter it privately in the same shell that launches the commands. |
| Region required / mismatched | Match `AWS_REGION`, the endpoint source region and the short-term key region. |
| 401 / unrecognized credential | Check expiration and that you entered a Bedrock key, then refresh it privately. |
| `400 Operation not allowed` | Check the actual Bedrock console and project plan; our console explicitly required a paid plan. Do not guess IAM or cross-Region causes from this error alone. |
| 403 AccessDenied | Check the key's principal, inference-profile and model permissions, and organizational restrictions. |
| Invalid model ID | Use `global.amazon.ergo-1.0` or the supported US profile, not the bare ID. |
| 400 mentions web search | Keep `web_search = "disabled"`; remove the `--search` launch option. |
| 400 mentions reasoning | Use `medium`; Ergo does not accept reasoning `none`. |

Continue with response and agent failures on the next page. Avoid changing several settings at once: preserve the sanitized status code, make one evidence-based fix, and rerun only the failed stage when appropriate.

<!-- pagebreak -->

## 12. Troubleshoot responses and local tools

| Symptom | What to check or change |
| --- | --- |
| Empty or incomplete API answer | Reasoning consumes output allowance. AWS recommends at least 8,192 output tokens. Inspect status before raising the limit. |
| 429 / throttled | Inspect quota and current traffic. Wait or reduce work; do not rapidly rerun the video sequence. |
| API probe passes, Codex fails | Check `/status`, effective config overrides and the new session's environment. The probe does not prove CLI streaming/tool compatibility. |
| Wrong model selected | Inspect project and command-line model overrides. Confirm the custom provider and selected inference profile. |
| Metadata-not-found warning | AWS documents this as ignorable. Verify a successful response and local tool call separately. |
| File command denied | Confirm the command and workspace. Use workspace-write for the coding step, retaining approval controls. |
| Tests fail | Read the actual assertion. Ask Ergo to repair `expenses.py`; do not weaken the supplied acceptance tests. |
| Network timeout | The request might still have completed. Check AWS usage/status before retrying; the helper does not retry automatically. |

Do not invent a `model_max_output_tokens` TOML option to fix an empty Codex answer. The API helper explicitly sets `max_output_tokens`; client settings must come from the installed client's documentation. If a current CLI/provider compatibility error remains after the documented fixes, keep the sanitized error and versions and report the gap rather than presenting the run as successful.

### Ask for useful help

Share only the client version, operating system, region, selected model/provider, step that failed and sanitized error status. Do not share a full environment dump, token, credential file, account billing screenshot or unredacted session log.

**Recovery rule:** fix the first failing stage. A successful local preflight does not fix IAM, and an API response does not prove that local file tools work.

<!-- pagebreak -->

## 13. Switch back, clean up and record your result

Exit the Ergo session. Run `codex` without `--profile ergo` to use your existing base configuration again. Because the kit adds a separate profile, your previous default need not be replaced.

On zsh/Bash, remove the demo variables from this shell:

```bash
unset AWS_BEARER_TOKEN_BEDROCK
unset AWS_REGION
```

If you had a previous region, restore it instead of leaving it unset. On PowerShell:

```powershell
Remove-Item Env:AWS_BEARER_TOKEN_BEDROCK -ErrorAction SilentlyContinue
Remove-Item Env:AWS_REGION -ErrorAction SilentlyContinue
```

Unsetting a value does not revoke a key. If you created a long-term demo key, revoke it in AWS. Remove only the `ergo.config.toml` and skill directory you installed if you no longer want them; preserve other config files. Keep or delete the disposable demo after inspecting it.

### Completion worksheet

| Evidence | Record your result |
| --- | --- |
| Date and operating system | ______________________________ |
| Codex and Python versions | ______________________________ |
| Source region and inference profile | ______________________________ |
| Profile path | ______________________________ |
| Local preflight | Pass / Fail |
| Direct API probe | Pass / Fail / Not run |
| CLI provider/model verified | Pass / Fail |
| Local file read and follow-up turn | Pass / Fail |
| Five acceptance tests and correct JSON | Pass / Fail |
| Actual AWS usage reviewed | ______________________________ |
| Key cleanup completed | ______________________________ |

Save a sanitized copy with your rehearsal notes. This is the evidence you can show when explaining that the setup works.

<!-- pagebreak -->

## 14. Sources and update notes

Official references checked on **3 December 2026**. Numbers in the text map to these links. Recheck the current pages before publishing a new recording, especially profile syntax, model IDs, region availability, pricing and API-key screens.

**[1] AWS: Ergo with coding tools**
[Codex setup, provider settings, IAM example and troubleshooting](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html)

**[2] AWS: Ergo model card**
[Inference profiles, regional availability, supported APIs and prices](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)

**[3] AWS: Generate a Bedrock API key**
[Console flow, short-term expiration and identity permissions](https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys-generate.html)

**[4] OpenAI: Advanced configuration**
[Named profile files, version boundary and provider configuration scope](https://learn.chatgpt.com/docs/config-file/config-advanced)

**[5] OpenAI: Build skills**
[SKILL.md format, local discovery locations and invocation](https://learn.chatgpt.com/docs/build-skills)

**[6] OpenAI: Amazon Bedrock integration**
[Built-in provider scope and connection verification](https://learn.chatgpt.com/docs/amazon-bedrock)

**Official tool downloads**
[Node.js](https://nodejs.org/en/download) | [Python](https://www.python.org/downloads/) | [Git](https://git-scm.com/downloads) | [Codex CLI](https://developers.openai.com/codex/cli)

### Edition notes

This edition uses AWS's direct custom-provider route and OpenAI's current separate-profile format. The guidebook's helper tests use simulated responses; they are not evidence of a live Ergo model run. Use the completion worksheet for your own end-to-end validation.

The original tutorial materials can be reused under `REUSE.txt`. Third-party documentation, trademarks, services and model weights retain their own terms. No generated video or public download page is included merely by producing this planning kit.

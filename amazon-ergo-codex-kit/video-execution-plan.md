# Amazon Ergo with Codex video execution plan

## From preparation to recording and a free public giveaway

**Prepared for Sachin Uppal | Edition 1.3 | 3 December 2026**

Produce an approximately **26-minute English screen-recorded tutorial** showing how to use Codex to prepare an Amazon Ergo connection, then use Ergo inside Codex CLI to complete a small coding task. The audience is developers and technically curious beginners who can use a terminal but have not configured an alternative model provider.

The central promise is concrete: **“Connect Codex to Ergo, verify the route, and watch it create and test a working program.”** The free download contains the guidebook, the setup skill, templates, copyable prompts and the demo starter.

### Editorial choices

- Main route: AWS Bedrock Runtime's Responses API and Codex CLI, using AWS's documented custom provider settings.
- Main recording platform: macOS zsh. The guide carries Bash and PowerShell variations.
- Two roles for Codex: an existing working session helps with setup; the new Ergo-backed session performs the coding demo.
- Proof: configured route, successful response, local tool action, follow-up turn and independent tests.
- Format: real screen recording with short presenter introductions and chapter cards. Generated scenes are unnecessary for the software demonstration.

### Deliverables

One main video, one short teaser cut from the real recording, a thumbnail, captions, a chaptered description, a downloadable ZIP and a public download link. This package supplies the plan and giveaway files; recording, editing and publishing are subsequent execution steps.

<!-- pagebreak -->

## Verified access troubleshooting segment

Current recording status: The project is PAID / ACTIVE. A new request through AWS’s documented Responses route returned HTTP 400; model authorization remains NOT_AUTHORIZED and applied Ergo quota remains 0. The helper did not capture this attempt’s error body. A previous console message requested Advanced Features, but AWS documentation lists Bedrock as supported in the new experience. Activation is not an established remedy. Ergo has no benchmark output or quality score. Film a working Ergo opening only after API access, Codex routing and local tool checks pass. Six GPT comparison outputs are preserved.

Add a 3-4 minute chapter before the first model call. Show the Agent Toolkit banner, named-profile login, correct project selection, credential-sharing success, and the Bedrock console's paid-plan gate. Blur identity details and exclude the OAuth callback address entirely.

Narration: “My AWS login worked, but the model request returned Operation not allowed. Opening Bedrock in the same project showed the missing prerequisite: a paid plan. The upgrade screen keeps existing credits and has no upfront fee; usage is billed monthly. I selected the smallest available spend limit, twenty US dollars before tax. This is a spending ceiling, not a monthly subscription charge.”

Pause for the owner's billing decision and any private payment entry. Show the resulting plan state only after the upgrade actually completes. Re-run one bounded probe, then verify Codex status and a local file read. If the probe still fails, show the actual remaining error and keep the result pending. Do not claim that an IAM simulation or plan upgrade alone proves inference works. If the console requests Advanced Features, show the discrepancy with AWS’s supported-services and Region documentation. Ask AWS to clarify it; do not present irreversible activation as an established prerequisite or a quota fix.

Use `with_aws_login.py` as the preferred route for this project; it derives the token in memory. Keep the console-key chapter as an optional alternative. All Sydney commands are examples for this project's selected Region; viewers must confirm their own.

For the comparison chapter, open `benchmarks/2026-12-03` in the cookbook giveaway. Show the three unchanged prompts, original generated artifacts, independent test results, and mobile screenshots. Distinguish functional scores from visual review and elapsed task time from model-only latency. Preserve the Astra duplicate-ID failure and Sol mobile number wrapping as observed; do not silently repair either output.

<!-- pagebreak -->

## 1. Production sequence and stop conditions

Allow roughly one working day. These are planning estimates; account permissions or service quotas can add time.

| Phase | Estimated effort | Action | Exit condition |
| --- | --- | --- | --- |
| Verify | 30-45 min | Recheck official AWS/OpenAI pages, CLI version and kit contents. | Exact commands and source date recorded. |
| Rehearse | 45-90 min | Use a fresh demo folder and your own temporary AWS credential. | Guidebook completion worksheet passes. |
| Prepare | 20-30 min | Arrange windows, enable do-not-disturb, enlarge terminal text, test mic. | A short recording is readable and audible. |
| Record | 45-75 min | Capture the scenes below as separate clips. | Every scene has its visible proof and clean audio. |
| Edit | 90-150 min | Trim waits, add chapters/callouts, captions and credential cutaways. | Full review finds no missing step or exposed secret. |
| Release | 20-40 min | Upload ZIP, verify anonymous download, publish video and link. | A new viewer can download, extract and follow the kit. |

Stop a live recording if credentials, permissions or quotas block the route. Resolve the failing stage before shooting the successful walkthrough. Do not substitute a different model while leaving Ergo labels on screen.

### Before the first rehearsal

Use the guidebook's exact default route unless you intentionally update all matching settings. Record the actual OS, shell, CLI and Python versions. Open official sources in browser tabs. Keep the kit source and disposable demo folder separate so resets do not erase the giveaway.

Generate your own short-term Bedrock credential in the selected region. Enter it off-camera. Run the API probe and the agent demo once before filming. Note real duration and reported usage; use those measurements only for your own run, not as universal speed or cost claims.

<!-- pagebreak -->

## 2. Recording environment and assets

### Screen and audio

Record a 16:9 desktop at 1920 x 1080 or higher. Increase terminal and editor text until the config is readable at 1080p. Use a simple dark or light theme with clear contrast. Hide unrelated sidebars, personal project names, browser profiles, account details and notifications. Record a 20-second test and listen before continuing.

Keep three surfaces ready: the terminal, the kit/config editor and the AWS console. Use the presenter camera briefly for the opening, transitions and closing. Keep the screen large during commands. Move the pointer deliberately and pause after each important result.

### Assets to prepare

- A clean copy of the giveaway ZIP and an extracted kit.
- A fresh demo folder containing only TASK.md, the CSV and acceptance tests.
- A private rehearsal log with versions, elapsed time and actual usage.
- Chapter cards: “Connect”, “Verify”, “Build”, “Troubleshoot”, “Get the free kit”.
- A simple route graphic: Terminal -> Codex CLI -> Bedrock Runtime -> Ergo.
- A credential cutaway card: “Pause recording. Enter your own key privately.”
- A success screenshot from the real demo, showing the tests and total 80.

### File organization for the editor

Use clip names such as `01-hook`, `02-route`, `03-tools`, `04-codex-setup`, `05-aws-access`, `06-private-entry`, `07-profile`, `08-verification`, `09-build`, `10-fix`, `11-cleanup`, `12-download`. Store raw footage privately. Keep private credential footage out of the edit project whenever possible; preventing capture is more reliable than relying on blur.

### Reset without changing history

For a second take, create a new disposable demo directory with the starter files. Do not delete existing project work or reset the user's default Codex configuration. Keep a successful rehearsal clip only as a clearly labeled backup, never as a replacement disguised as a new live result.

<!-- pagebreak -->

## 3. Chapter timeline

The timestamps below are targets for a 26-minute edit. Update the published chapter list to match the final cut.

| Time | Chapter | Visible result |
| --- | --- | --- |
| 00:00-00:45 | Show the outcome | Actual passing tests and summary JSON. |
| 00:45-02:15 | Explain the route | Four-step request diagram and provider distinction. |
| 02:15-03:45 | Costs and prerequisites | Free kit vs metered AWS usage; required tools. |
| 03:45-06:00 | Install tools and skill | Client versions and skill available in Codex. |
| 06:00-08:15 | Ask Codex to prepare setup | Separate profile created; default config preserved. |
| 08:15-10:45 | AWS access and private key entry | Region, IAM explanation, credential presence only. |
| 10:45-12:30 | Explain the profile | Key settings visible with no credential values. |
| 12:30-15:00 | Verify API, route and tools | API pass, `/status`, real file read and follow-up. |
| 15:00-20:00 | Build the coding demo | New program, passing acceptance tests, correct totals. |
| 20:00-23:00 | Diagnose common failures | Three high-value fixes and how to isolate the stage. |
| 23:00-24:15 | Switch back and clean up | Normal launch and credential cleanup. |
| 24:15-26:00 | Show the free giveaway | ZIP contents and exact starting instructions. |

Do not speak continuously over commands. Give viewers time to read. Time-compress long model waits with an “elapsed time” label that reflects the actual recording. Keep the command, important tool actions and final result visible.

The next pages provide recording cues. The quoted narration is ready to adapt into your voice; the screen actions are the evidence that makes each section useful.

<!-- pagebreak -->

## 4. Scenes 1 to 3: establish the promise

### Scene 1 | 00:00-00:45 | Outcome first

**Show:** the real coding demo's test run, followed by `summary.json` with six transactions and total 80. Then cut to the presenter.

**Say:** “This program was built by Amazon Ergo running inside Codex CLI. In this walkthrough, we will set up the connection, check that the correct model is selected, and verify that it can edit files and run tests. I have also included the guide, a reusable Codex skill and the practice project as a free download.”

**Capture:** three seconds of clean test output and three seconds of the JSON before moving on. Use this opening only after obtaining a real successful Ergo rehearsal.

### Scene 2 | 00:45-02:15 | Explain the route

**Show:** Terminal -> Codex CLI -> Bedrock Runtime -> Ergo. Highlight the local tools and remote model separately.

**Say:** “Codex is the coding interface and tool runner. Ergo is the model answering through Amazon Bedrock. For this route, the model runs on AWS. We are using the direct Responses API configuration in Amazon's Codex guide, so we do not need to host the model ourselves.”

**Explain:** the custom provider is named `bedrock-runtime`. Do not imply that every Codex desktop model picker already lists Ergo. Show the official AWS guide briefly and leave its source link in the description.

### Scene 3 | 02:15-03:45 | Set expectations

**Show:** the prerequisite list and a cost card dated 3 December 2026.

**Say:** “The download is free. Model requests are billed by AWS. This example uses the Global inference profile from Sydney. If your company requires a particular processing geography, choose the approved route before following the commands. You need Codex CLI, Git, Python 3.11 or newer, and an AWS identity with Ergo invocation access.”

**Proof:** show current official pricing rather than promising a total tutorial price. If giving the guide's $0.025 example, state the exact assumed token counts.

<!-- pagebreak -->

## 5. Scenes 4 and 5: let Codex help with setup

### Scene 4 | 03:45-06:00 | Install tools and the skill

**Show:** the extracted ZIP, `START-HERE.md`, the skill folder and version commands. Install missing tools during rehearsal; show a short, labeled clip of installation if useful.

**Say:** “The kit includes the manual instructions and an optional setup skill. A skill is a reusable workflow for a Codex session that is already working. It does not supply an AWS account or a key. Copy the whole skill folder, including its supporting files, into your local skills directory.”

**Do:** copy to `~/.agents/skills/amazon-ergo-setup` only if no conflicting skill exists. Show `$amazon-ergo-setup` in an existing working Codex session. If discovery does not update, restart Codex. Keep a manual path visible in the guide for viewers who do not have a setup assistant yet.

**Proof:** the selected skill has the correct name; client version is at least 0.134.0 for this profile format.

### Scene 5 | 06:00-08:15 | Prepare with a precise prompt

**Show:** Prompt 1 from `prompts.txt`, then the actual setup agent actions.

**Say:** “I am asking Codex to inspect the environment and prepare a separate Ergo profile. This setup session can use my existing model. Once the connection is ready, we will launch a new session that uses Ergo. The prompt stops before the first paid model request so the transition is visible.”

**Do:** allow local inspection and profile preparation. If Codex asks for a private key in chat, correct it and use the private terminal procedure. Show the profile file destination and the absence of a secret value.

**Proof:** `ergo.config.toml` exists; the existing default config is preserved. If viewers prefer manual setup, display the included `install_profile.py` command as the equivalent action.

**Recovery:** a conflicting profile is a compare-and-back-up situation. Do not overwrite it for a cleaner take. Explain that the installer intentionally refuses different existing content.

<!-- pagebreak -->

## 6. Scenes 6 and 7: AWS access and exact configuration

### Scene 6 | 08:15-10:45 | Get access without exposing credentials

**Show:** the AWS console with account details hidden, the Sydney selected Region, API keys navigation, and the IAM policy example in the kit.

**Say:** “The key and its permissions are separate concerns. A short-term key inherits the permissions of the identity that creates it. The identity needs permission to invoke the Ergo inference profile and model. If you are using a company account, your AWS administrator may need to grant that access.”

**Do:** show the key-generation navigation before the key is revealed. Stop the capture. Generate and enter the key privately in the same terminal used for the remaining commands. Resume with the preflight output showing only that the credential variable is present.

**Say after the cut:** “I entered my own key off-camera. It is set in this terminal's environment, and I will launch Codex from this same terminal. You must use your own key.”

**Proof:** the region matches in all three places: token source, `AWS_REGION` and endpoint URL. Avoid recording an actual token even if you intend to blur it later.

### Scene 7 | 10:45-12:30 | Walk through the profile

**Show:** the supplied TOML at a readable size, highlighting one field at a time.

**Say:** “The model is an inference profile ID. The base model ID alone will fail. The provider sends Responses API requests to Bedrock. This line names the environment variable containing the key; it does not contain the key. Reasoning stays on, and hosted web search is disabled for this route.”

**Do:** show `codex --profile ergo` and the current separate-file profile convention. Mention that trusted project or command-line overrides can still affect effective settings, which is why `/status` matters.

**Proof:** use the actual profile file, not a recreated screenshot with settings different from the run.

<!-- pagebreak -->

## 7. Scenes 8 and 9: show the proof

### Scene 8 | 12:30-15:00 | Verify in stages

**Do:** run preflight, then the dry-run probe. Explain the next command makes a billable request, and run `smoke_test.py --live` once. Capture the completed marker check and returned usage.

**Say:** “This first check isolates the API connection. Next we test Codex itself, because a successful API call does not prove the coding tools work.”

Launch the read-only Codex session in the starter demo folder. Open `/status`; show the selected provider and model. Ask for `ERGO_OK`, then ask it to read TASK.md in a separate turn. Capture the real file tool action and the six-transactions, total-80 answer.

**Proof:** a genuine API result, verified route, tool read and follow-up turn. On any error, pause and use the troubleshooting chapter before continuing.

### Scene 9 | 15:00-20:00 | Build and independently test

**Do:** exit and launch a workspace-write session. Paste Prompt 3. Show Ergo reading the task and creating `expenses.py`. Keep the CSV and tests visible as supplied inputs. Let it run the tests and repair its implementation if needed.

**Say:** “This task is deliberately small enough to inspect. We know the expected totals, and the test file also checks invalid inputs and decimal addition. We are looking for observable results: a real file, tests that actually ran, and the correct JSON.”

After the agent finishes, rerun the acceptance tests yourself in the terminal. Run the sample command and inspect the JSON. Compare the supplied tests and CSV to the originals if needed.

**Proof:** all five test methods pass, total 80, six transactions, correct category totals, and inputs/tests unchanged. If you show a failed attempt, preserve the real error and subsequent fix. Do not edit test output or use a prebuilt solution while describing it as a live model result.

**Optional narration:** “This is one reproducible example, not a benchmark of every coding task.” Keep performance claims tied to the actual recording.

<!-- pagebreak -->

## 8. Scenes 10 to 12: recovery and giveaway

### Scene 10 | 20:00-23:00 | Explain three useful fixes

Use the guide's table and sanitized real errors if available. Do not deliberately make repeated failed paid calls for footage.

1. **Wrong model ID:** show the difference between the bare model ID and the Global/US inference profiles.
2. **Credential, region or IAM failure:** explain same-shell entry, matching regions and the key's actual principal.
3. **Web search or profile format failure:** show disabled web search and the current separate profile file.

**Say:** “Start at the first failing stage. A local check cannot prove AWS permissions, and a successful API call cannot prove the agent loop. Keep the error status, make one targeted fix, and rerun that stage.”

### Scene 11 | 23:00-24:15 | Switch back

**Show:** exit from Ergo, the normal `codex` launch command and the variable cleanup commands. Explain any AWS-side key revocation without revealing credentials.

**Say:** “Leaving off the Ergo profile uses your existing base configuration. Unsetting a variable removes it from this terminal; it does not revoke an AWS key. Revoke a long-term demo key in AWS when you no longer need it.”

### Scene 12 | 24:15-26:00 | Hand the viewer a working kit

**Show:** ZIP contents, the guidebook, skill folder, prompts and starter demo. Preview the completion worksheet.

**Say:** “Download the free kit from the link in the description. Start with START-HERE, follow the guidebook, and use the included skill if you want Codex to help prepare the setup. The sample has its own acceptance tests so you can check your result. If you get stuck, share the step and sanitized error code, never your key.”

**Call to action:** “Try the small demo first, then tell me what you want to build with it.” A subscription can be optional; keep the promised giveaway available without payment.

<!-- pagebreak -->

## 9. Editing, captions and visual callouts

Edit the real workflow in the same dependency order as the guide. Trim downloads and model waits, retaining enough context to see what command started each operation and how it ended. Label accelerated footage. Do not cut away the permission or authentication step in a way that makes it appear automatic.

### Required callouts

- “Free learning kit. AWS usage is billed separately.”
- “Codex CLI + Bedrock Runtime + Ergo.”
- “Use an inference profile ID.”
- “Private key entry: recording paused.”
- “Current Codex: separate ergo.config.toml.”
- “Verify /status, then local tool use.”
- “Tests must pass; do not change the acceptance tests.”

Use one callout at a time. Keep important commands unobstructed. Show captions below or beside the command area. Spellcheck `AWS_BEARER_TOKEN_BEDROCK`, `ap-southeast-2`, `wire_api`, `global.amazon.ergo-1.0` and `SKILL.md`; automatic captioning often corrupts identifiers.

### Thumbnail concept

Large text: **“ERGO IN CODEX”**. Small secondary text: **“SETUP + FREE KIT”**. Use a clean cropped terminal showing the model name and a passing test, plus your face if that matches the channel. Avoid an AWS key, private account names or a claim that model usage is free.

### Short teaser

Create a 45-60 second vertical cut: show the result in the first five seconds, explain the route in one sentence, show a fast profile-to-test sequence, and direct viewers to the full tutorial. Reframe screen captures so the active line remains legible. Link to the main video and giveaway rather than trying to fit every setup command into the teaser.

### Final media files

Export a standard 1080p or higher video, a thumbnail and reviewed captions. Check playback on both a laptop and a phone. Upload privately first to inspect transcoding and caption timing before the public release.

<!-- pagebreak -->

## 10. Publish the free download and description

Use a public file host or repository release that lets a viewer download the ZIP without requesting access. Include the PDFs, Markdown sources, skill folder, prompts, demo, reuse notice and validation record. Do not include raw footage, local auth files, logs, caches or a filled credential file.

Before publication, open the download link in a signed-out browser. Download and extract the file, open both PDFs, and check that the skill's supporting folders are present. Compute a SHA-256 checksum for the final ZIP and publish it alongside the download when practical. The generated kit checksum must be refreshed if files change.

### Suggested video title

**Set Up Amazon Ergo in Codex: Step-by-Step Bedrock Guide + Free Skill**

### Ready-to-adapt description

In this tutorial, I use Codex to prepare an Amazon Ergo connection, then run Ergo inside Codex CLI through Amazon Bedrock. We verify the model route, test local tools, and build a Python expense summarizer with independent acceptance tests.

Free kit: insert your verified public ZIP download link before publishing.

The download includes the guidebook, setup skill, config templates, prompts and practice project. The learning materials are free; AWS usage is billed to your own account. The walkthrough uses ap-southeast-2 and global.amazon.ergo-1.0. Reference instructions were checked on 3 December 2026; see the kit for supported versions and update notes.

Paste the actual final chapter timestamps. Add the AWS Ergo coding-tools guide, AWS model card, Bedrock API-key guide and OpenAI profile/skill documentation from the guidebook's Sources chapter.

### Suggested pinned comment

“Start with START-HERE in the free kit. If your setup fails, share your Codex version, the step and a sanitized error code. Never post an API key. I will note setup changes here and in the updated guide.”

The description and comment are drafts for you to publish. No upload or message has been sent by preparing this plan.

<!-- pagebreak -->

## 11. Final review and maintenance

### Technical review

- The recorded model and provider match the advertised route.
- A real AWS request succeeds with your own credential.
- Codex reads a file and completes a follow-up turn.
- Ergo creates the program and all supplied tests pass independently.
- The recorded profile matches the download's template or the difference is documented.
- Price, region availability and profile syntax are rechecked on recording day.

### Viewer review

- A new viewer can tell which commands run from the kit root and which run from the demo folder.
- Mac/Linux and Windows variations are clearly distinguished.
- Key entry happens privately; every captured frame has been reviewed for secrets.
- Terminal text and captions remain readable on a phone.
- Commands, results, timestamps and the public download link match the final edit.
- The giveaway opens while signed out, and no unfilled publishing instruction remains in the description.

### After release

Collect failure reports by stage: install, AWS access, credential entry, profile, API, Codex tools or demo. Reproduce a reported issue before changing the instructions. Keep a dated change note in the kit for fixes that affect commands or screenshots.

When AWS changes model IDs, supported regions, API behavior or pricing, update the source reference and affected templates together. When Codex changes profile or skill conventions, update the installation section and rerun local helper checks. Rehearse the live route again before labeling the new edition verified.

### Definition of done

The production is complete when the public video demonstrates the full working route, its giveaway can be downloaded and followed independently, its actual commands match the current guide, and its live proof is recorded. The planning package is ready when those actions are concrete and all local assets are validated; it does not replace the live rehearsal.

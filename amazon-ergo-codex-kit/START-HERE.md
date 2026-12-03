# Amazon Ergo with Codex: free setup kit

Learn to connect **Codex CLI to Amazon Ergo through Amazon Bedrock**, then prove it can edit files and run a small coding task.

Prepared for Sachin Uppal. Edition 1.3, 3 December 2026. The guide and templates are free to share; AWS model usage is billed to your own project. This is an independent educational kit, not an official Amazon or OpenAI publication.

## Open these first

1. `guidebook.pdf` - the step-by-step reader guide, including Windows notes and troubleshooting.
2. `video-execution-plan.pdf` - the creator's production plan, scene timings, narration, screen actions, proof points and release checklist.
3. `skill/amazon-ergo-setup/SKILL.md` - the reusable Codex workflow. Install the entire `amazon-ergo-setup` folder, not just this file.
4. `prompts.txt` - copyable prompts for setup, verification, the demo, recovery and rollback.
5. `demo/` - a small task, fictional CSV data and independent acceptance tests. `expenses.py` is intentionally absent: Ergo creates it during the tutorial.

The Markdown files are editable sources for the PDFs. Keep the skill's `references`, `assets`, and `scripts` folders together. The helpers use Python 3.11+. The named-profile token wrapper additionally uses boto3, botocore[crt] and aws-bedrock-token-generator through uv.

**New AWS experience:** start with `skill/amazon-ergo-setup/references/aws-project-setup.md`. It covers Agent Toolkit, browser login, selected Region, the observed paid-plan gate, spending controls and the preferred in-memory token wrapper. The example Region is Sydney; use your project's confirmed selected Region.

**Current evidence:** login and AWS MCP work; the original console gate required a paid plan for Bedrock. The owner completed the upgrade; AWS reports PAID / ACTIVE. A fresh Ergo probe still returned Operation not allowed and model authorization remains NOT_AUTHORIZED. The later console check now requires advanced features and shows a zero applied Ergo quota. Activation is irreversible and removes spend limits; an owner decision is pending. A successful Ergo response and the three Ergo experiment outputs remain unverified.

## Fast path

Work from this kit's root directory. Follow the guidebook for AWS credential creation and private entry before running live calls.

```bash
python3 skill/amazon-ergo-setup/scripts/install_profile.py --region ap-southeast-2
python3 skill/amazon-ergo-setup/scripts/preflight.py
python3 skill/amazon-ergo-setup/scripts/smoke_test.py
```

The last command is a dry run. After choosing to make a billable request:

```bash
python3 skill/amazon-ergo-setup/scripts/smoke_test.py --live
codex --profile ergo --sandbox read-only --ask-for-approval on-request
```

Windows uses `py -3` in place of `python3`. The shell commands for entering credentials differ; use the matching guidebook section.

## What has been verified

Official AWS and OpenAI instructions were checked on 3 December 2026. Local CLI version/help, profile syntax, installer behavior, credential-safe preflight and mocked API handling are checked separately in `VALIDATION.md`. The real AWS probes, including the post-upgrade test, failed before generation; further diagnosis is needed before the Ergo experiments can run. Do not describe a dry run, successful login or mocked test as a live model result.

## Sharing

Share the ZIP or these files with the attribution and `REUSE.txt` included. No subscriber account, email address or payment is required by the kit. The publisher chooses the download host. No public upload is performed by creating this package.

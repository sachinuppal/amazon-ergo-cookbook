# What is Amazon Ergo?

Amazon describes Ergo as an open-weights model for software engineering and agent workflows. It was announced on 1 December 2026. See the [announcement](https://www.aboutamazon.com/amazon-ergo) for vendor claims and the [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html) for current capabilities.

The pieces in this tutorial serve different purposes:

| Piece | Role |
| --- | --- |
| Amazon Ergo | The model generating responses |
| Amazon Bedrock | The managed model-access service used here |
| Codex CLI | The client that connects model responses to your local workflow |
| Agent Toolkit for AWS | AWS tools and guidance for the coding agent |
| This cookbook's setup skill | A reusable workflow that checks prerequisites, configures Codex and validates behavior |

Installing a skill does not grant cloud permissions. A successful browser login does not prove model access. A completed direct API probe does not prove the full Codex tool loop works. The [guidebook](../amazon-ergo-codex-kit/guidebook.md) checks each gate separately.

This walkthrough uses a managed Bedrock endpoint; no model-weight download or GPU server is needed. Self-hosting is a separate project with hardware, runtime and license considerations. Follow the official [Amazon-FMR repository](https://huggingface.co/Amazon-FMR/Ergo) and current runtime recipes before choosing hardware.

The model card checked on 3 December lists text input/output. Do not infer vision support from a keyword or an unrelated model. Likewise, use the exact client configuration in the [coding-tool guide](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html), rather than assuming all OpenAI-compatible APIs have identical behavior.

Next: [install the skill](install-skill.md), [follow the guidebook](../amazon-ergo-codex-kit/guidebook.md), or [inspect the experiments](../benchmarks/2026-12-03/README.md).

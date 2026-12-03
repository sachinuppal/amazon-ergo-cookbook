# Costs, credits and spend controls

The cookbook is free to download. Managed inference, self-hosted hardware and other AWS resources have separate costs. Downloadable weights do not make hosted inference free.

For dated rates, route distinctions and a worked bounded-probe example, read the pricing chapter in the [guidebook](../amazon-ergo-codex-kit/guidebook.md). Recheck the [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html) and your actual billing terms before spending.

For a simple request without caching:

```text
estimated token cost =
  input tokens / 1,000,000 × input price per million
  + output tokens / 1,000,000 × output price per million
```

If caching is used, separate cached and uncached input using the applicable rates and measured usage. A token ceiling is not a dollar budget. Future agent turns, retries and other cloud services are separate.

The observed project upgrade kept existing credits and offered a US$20 monthly spend limit before tax. That limit is not a monthly subscription fee or a universal guarantee that no other charges can occur. The owner's screen showed no early cost controls enabled. Check the live AWS Settings > Billing page for your terms, credits, tax treatment, limit and pause behavior.

Paid-plan status and successful model invocation are different checks. In this project's case, the upgrade completed but the next Ergo probe still failed. See [access troubleshooting](access-troubleshooting.md).

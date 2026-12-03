# Research sources and evidence

Checked 3 December 2026. These are sources for this learning repository, not an endorsement or a claim that every example has been run.

## Search demand

- [Google Trends: Amazon Ergo, worldwide, past seven days](https://trends.google.com/trends/explore?date=now%207-d&q=Amazon%20Ergo). Related-query and time-series responses were retrieved through the SerpApi endpoint available through treg. Google Trends data changes over time.
- Google autocomplete was sampled through Serper for `amazon ergo` in US, India and Australia; `amazon ergo pricing`, `amazon ergo codex`, and `amazon ergo vs` in the US. Language: English. A suggestion is a discovery signal, not proof of monthly search volume.
- Historical Google Ads keyword-volume data was retrieved through DataForSEO for the exact 100 phrases, English, worldwide. Ninety-nine estimates were null. The sole numerical estimate covers pre-launch months and is excluded from present-demand claims.
- [Google: related and rising searches](https://support.google.com/trends/answer/4355000) and [Google: Trends data limitations](https://support.google.com/trends/answer/4365533) explain the metrics. “Breakout” indicates relative growth, not an absolute audience size.

Raw API extracts are retained privately by the maintainer and are not bundled. Review provider redistribution terms before sharing those extracts. This public collection uses the curated [100-keyword map](KEYWORDS-100.md) and original editorial analysis. Retrieval cost was US$0.126. Neither repository traffic nor future search rankings has been measured.

## Product and technical claims

| Primary source | Use in the repository |
| --- | --- |
| [Amazon announcement](https://www.aboutamazon.com/amazon-ergo) | Launch date, positioning and vendor claims, clearly attributed |
| [AWS Bedrock model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html) | Model IDs, APIs, modalities, context/output limits, routing and dated prices |
| [AWS coding-tool guide](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html) | Codex, Claude Code, OpenCode and Kiro configuration; client-specific limits |
| [Amazon-FMR Ergo on Hugging Face](https://huggingface.co/Amazon-FMR/Ergo) | Official weights, precision variants, runtime links and model license |
| [Agent Toolkit for AWS](https://github.com/aws/agent-toolkit-for-aws) | Toolkit setup, current installation instructions and project workflow |
| [GitHub README documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) | Repository homepage structure and rendering |

For runtime installation instructions, follow the current official recipes linked by the model card; do not label a hardware configuration as personally tested until it has actually been run. For third-party comparisons, a search suggestion does not establish a model's exact release identity, availability or performance.

## Firsthand evidence

Our [current setup status](../SETUP-STATUS.md) distinguishes successful login/local checks, the completed paid upgrade, and the still-failing live Ergo probe. The [recorded experiment results](../benchmarks/2026-12-03/RESULTS.md) preserve six GPT outputs and no Ergo score. These observations support the troubleshooting case study and benchmark methodology; they do not establish a general model ranking.

On every future update, record the source, observation date, client/model version where relevant, and whether the finding is documented, locally verified, live verified, blocked or experimental.

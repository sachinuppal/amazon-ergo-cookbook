# Amazon Ergo Cookbook

**Set up Ergo in Codex, troubleshoot AWS access, and inspect reproducible coding experiments.**

[![Checks](https://github.com/sachinuppal/amazon-ergo-cookbook/actions/workflows/checks.yml/badge.svg)](https://github.com/sachinuppal/amazon-ergo-cookbook/actions/workflows/checks.yml)
[![Download kit](https://img.shields.io/badge/download-free_learning_kit-007F83)](https://github.com/sachinuppal/amazon-ergo-cookbook/releases/latest)

An independent learning resource by **Sachin Uppal**. Includes an installable Codex skill, a detailed guidebook, a video production plan, small coding tasks, recorded experiments and a sourced content roadmap. Learning materials are free to reuse under [REUSE.txt](REUSE.txt); AWS inference and hosting have their own costs and terms.

> **Honest status · 3 December 2026:** The project is PAID / ACTIVE. A new request through AWS’s documented Responses route returned HTTP 400; model authorization remains NOT_AUTHORIZED and applied Ergo quota remains 0. The helper did not capture this attempt’s error body. A previous console message requested Advanced Features, but AWS documentation lists Bedrock as supported in the new experience. Activation is not an established remedy. Ergo has no benchmark output or quality score. [Current evidence](SETUP-STATUS.md) · [How to test](docs/test-ergo.md).

## Start here

| I want to… | Open this |
| --- | --- |
| Understand Ergo and the tools around it | [Overview](docs/overview.md) |
| Follow the complete setup walkthrough | [Guidebook](amazon-ergo-codex-kit/guidebook.md) |
| Download PDFs and the ready-to-share ZIP | [Latest release](https://github.com/sachinuppal/amazon-ergo-cookbook/releases/latest) |
| Test the documented API route | [Bounded smoke test and next steps](docs/test-ergo.md) |
| Install the reusable Codex skill | [Skill installation](docs/install-skill.md) |
| Resolve login, plan or model access failures | [Access troubleshooting](docs/access-troubleshooting.md) |
| Understand prices and spending controls | [Cost guide](docs/costs.md) |
| Inspect the three comparison experiments | [Methodology](benchmarks/2026-12-03/README.md) · [Results](benchmarks/2026-12-03/RESULTS.md) |
| Practice on a small fictional dataset | [Expense-summary starter](amazon-ergo-codex-kit/demo/TASK.md) |
| Record a tutorial | [Video execution plan](amazon-ergo-codex-kit/video-execution-plan.md) · [Comparison runbook](benchmarks/2026-12-03/VIDEO-RUNBOOK.md) |
| Find a resource or suggest the next guide | [Sources](research/SOURCES.md) · [Roadmap](ROADMAP.md) |

The v0.1.1 PDF/ZIP release is historical. Its claim that Advanced Features is a prerequisite is superseded by the current source guidance linked above. Use the checkout below for the correction.

## Get the kit

```sh
git clone https://github.com/sachinuppal/amazon-ergo-cookbook.git
cd amazon-ergo-cookbook
```

Read the [kit's start page](amazon-ergo-codex-kit/START-HERE.md) before running setup. For a no-cloud check of the helpers:

```sh
python3 -m unittest discover -s amazon-ergo-codex-kit/tests -v
```

Install the **entire** `amazon-ergo-setup` folder, including its references, scripts and assets. Then use this prompt in a working Codex session:

```text
Use $amazon-ergo-setup to check my AWS project and selected Region,
configure a separate Ergo profile, and verify model access and local tools.
Reuse my chosen AWS profile. Never print credentials or replace my default model.
```

The example uses Sydney (`ap-southeast-2`). Confirm your own selected Region and allowed inference route; a global inference profile may process outside the source Region. The skill configures a separate provider and preserves the default model. It does not supply an AWS project or a model entitlement.

## Three experiments, with the evidence attached

| Experiment | What it checks | Astra | Sol | Ergo |
| --- | --- | ---: | ---: | --- |
| Shopping cart | Rounding, validation, coupons and shipping | 46/46 | 46/46 | Not run |
| Ledger reconciliation | Duplicates, refunds, time zones and currencies | 26/26 | 26/26 | Not run |
| Expense tracker | Persistence, add/delete/filter/reset and UI behavior | 4/21 | 21/21 | Not run |

Original labels: **GPT-6.2 Astra**, **GPT-6.2 Sol**, **Amazon Ergo 1.0**. Availability of those exact models depends on the environment. These are one-response demonstrations, with no repair turns, not a general model ranking. The [results](benchmarks/2026-12-03/RESULTS.md) explain shared failure causes, mobile visual issues, transport differences and timing limitations. Setup failure is never scored as model quality.

## Grow this into a useful reference

The [100-keyword map](research/KEYWORDS-100.md) covers setup, access, APIs, costs, comparisons, benchmarks, open weights and production questions. **22 phrases have sampled Trends/autocomplete signals; 78 are forecast opportunities.** The map is an editorial backlog, not a claim of 100 high-volume searches.

We prioritize working examples, clear failure reports and dated primary sources. See [the roadmap](ROADMAP.md), [contribution guidance](CONTRIBUTING.md) and [changelog](CHANGELOG.md). No background research schedule is enabled by this repository.

## Official starting points

- [Amazon Ergo announcement](https://www.aboutamazon.com/amazon-ergo)
- [AWS Bedrock model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- [AWS coding-tool guide](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html)
- [Amazon-FMR model weights](https://huggingface.co/Amazon-FMR/Ergo)
- [Agent Toolkit for AWS](https://github.com/aws/agent-toolkit-for-aws)

This project is not endorsed by Amazon, AWS or OpenAI. The tutorial's reuse terms do not grant rights to vendor trademarks, third-party documentation or model weights.

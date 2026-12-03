# Three-task model comparison for a video

Requested models: Amazon Ergo 1.0, GPT-6.2 Astra, GPT-6.2 Sol. Prepared 3 December 2026.

| Experiment | Viewer-visible demonstration | Evidence |
| --- | --- | --- |
| Fix a shopping cart | Half-cent rounding, coupons and free-shipping edge cases | Behavioral Python checks |
| Reconcile a messy ledger | Duplicate webhooks, refunds, time zones and misleading customer notes | Exact JSON against an independently computed answer |
| Build Launch Budget | Add, filter, delete and reload expenses; desktop/mobile views | Browser checks and screenshots |

These are single-response generation tests. Models get the same task prompts, no tools, no repair turn and no grading code. They do not measure full agentic coding workflows. Each model gets one recorded attempt per task. A small sample supports observations about these tasks, not a general model ranking.

Prompts and grading criteria are fixed before outputs are reviewed. No cherry-picking or silent retries. A model-access error is recorded separately and is not a zero on task quality. The Python code uses only standard libraries, and the interface runs locally without external dependencies or cloud deployments.

GPT runs use the authenticated local Codex CLI, medium reasoning, an empty temporary working directory, ignored user configuration, disabled project instructions and disabled tools/connectors. Both receive the same user prompt; Codex still supplies its own model-specific system instructions, so the complete serialized requests are not identical. Ergo smoke tests used only the existing amazon-ergo AWS profile, after the user authorized global routing for the test. Both Converse through AWS MCP and the documented direct Responses API returned Operation not allowed. No Ergo benchmark output was generated. A later Chrome check explicitly showed a paid-plan gate for Bedrock. The owner has since completed the upgrade with a US$20 monthly spend limit; AWS then reported PAID / ACTIVE; this predates Advanced Features activation. A fresh Responses probe still returned HTTP 400 Operation not allowed; model availability remains NOT_AUTHORIZED. See aws-console-access-check.json and ergo-smoke-after-upgrade.json. Earlier errors remain in ergo-smoke-test.json and ergo-smoke-responses.json; AWS-SUPPORT-BRIEF.md now records the submitted support narrative. Different transports can add different overhead; total elapsed time is not a pure model-speed comparison. A setting named medium is not guaranteed to use equal compute across providers. Do not compare subscription usage with API dollar cost as if both were measured invoices.

The original standalone CLI (0.144.6) failed to access the selected GPT models and produced no scored outputs. Those attempts are preserved locally under setup-failures. The successful runs use the desktop app's bundled CLI (0.173.0-alpha.4.1). Its own network retries are counted in each run.json where logged; observed time includes those retries. Each scored result is the first completed response for that task/model, not a selected best attempt.

Run the two GPT models with:

```sh
python3 scripts/run_gpt.py
```

This skips recorded runs rather than overwriting them. Outputs are under results/MODEL/TASK. Raw responses are included. Event logs, unsuccessful client setup attempts and authentication/configuration files are retained privately for audit and are excluded from this public edition. Review logs before public release; publish task prompts, generated files, scores and screenshots rather than authentication/configuration files.

Reference links:
- [Ergo model card and prices](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- [AWS project Region rules and Bedrock exception](https://docs.aws.amazon.com/accounts/latest/reference/project-regions.html)
- [Actual AWS managed regional policy](https://docs.aws.amazon.com/accounts/latest/reference/scps-and-rcps-for-projects.html)

No AWS plan upgrades, IAM changes, alternative AWS profiles or resource deployments are authorized by this benchmark harness.

## Reproduce locally

Python 3.11+ is required. Browser checks use Node.js 20+ and Playwright. Install the pinned browser dependency from this directory with `npm ci`, then `npx playwright install chromium`.

The GPT model names above identify the original Codex environment. They are not a promise of availability in every Codex installation or a mapping to public API model names. Use a client and account entitled to those exact versions to reproduce the comparison. Set `BENCH_CODEX_BIN` to that executable if it is not the `codex` on your PATH. The harness requires the flags shown in `scripts/run_gpt.py`; check `codex exec --help` first.

```sh
python3 scripts/grade_cart.py results/gpt-6.2-astra/01-cart/solution.py
python3 scripts/grade_ledger.py results/gpt-6.2-sol/02-ledger/answer.json
node scripts/grade_interface.cjs results/gpt-6.2-sol/03-interface/index.html
python3 scripts/report.py
```

The browser grader writes screenshots beside its input. To preserve published evidence, copy the generated app into a scratch directory before regrading it. `report.py` uses existing grade files where available. For a new model run, copy prompts, fixtures and scripts into a new dated benchmark directory; the runner skips existing results. Do not delete published outputs to force a rerun.

For a new Ergo probe, use the tested helpers in `../../amazon-ergo-codex-kit/skill/amazon-ergo-setup/` rather than the one-off historical smoke harness. Follow the named-profile wrapper instructions there. `aws-access-check.json` records the earlier FREE-plan observation; `aws-console-access-check.json` and `ergo-smoke-after-upgrade.json` record the later paid-plan check. The historical failure is not the current plan state.

The public release changes only script dependency discovery and documentation, not the six model responses, generated artifacts, grades or screenshots. `manifest.json` hashes this public edition. The original model data are unchanged.

## Later access diagnosis and prepared Ergo execution

The owner activated Advanced Features. A fresh console session now opens Bedrock without the previous service gate. Ergo still reports NOT_AUTHORIZED and applied quota 0; one post-activation Responses request returned HTTP 400 with no captured error body. The old plan-status API now returns ResourceNotFoundException (Missing data), so its earlier Paid / Active result is historical. Ergo has no benchmark output or quality score. See [the fresh probe](ergo-smoke-after-activation.json). Earlier records retain their original dates and outcomes. The [quota request](QUOTA-REQUEST.md) was authorized and rejected against AWS’s default value. A later console-key probe also returned Operation not allowed. A Bedrock Allowlisting case is submitted and Work in progress; see [latest evidence](ergo-smoke-console-key.json).

After AWS model access is resolved and the kit's bounded smoke test passes, run the prepared Ergo harness from this benchmark directory:

```sh
python3 scripts/run_ergo.py
uv run --with boto3 --with 'botocore[crt]' --with aws-bedrock-token-generator python ../../amazon-ergo-codex-kit/skill/amazon-ergo-setup/scripts/with_aws_login.py --aws-profile amazon-ergo --region ap-southeast-2 -- python scripts/run_ergo.py --live
python3 scripts/report.py
```

The first command is a dry run. The live command sends at most three requests sequentially and stops on the first failure. It uses the exact existing prompts, medium reasoning, no tools or extra system prompt, a 32,768-token output ceiling, a 300-second timeout and no automatic retries. The higher output ceiling allows for both reasoning and generated code. It differs from the GPT client-managed output limit and must be disclosed. At the model card's Global output rate of $3/million, three completely used output allowances total about $0.295, plus input tokens; this is an estimate, not a bill or project spend cap.

`--task 01-cart`, `--task 02-ledger` or `--task 03-interface` selects one request. Existing evidence is never overwritten. An incomplete or failed run stops subsequent execution and is preserved; use a new dated benchmark for an intentionally separate retry. The wrapper uses the explicitly named profile and never prints the bearer token. Review generated code before executing the graders. `report.py` grades completed outputs using the same fixed criteria and retains existing GPT grades.

Run the offline evidence-safety tests with `python3 -m unittest discover -s tests -v`. These tests use synthetic responses and are not Ergo measurements.

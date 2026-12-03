# Contributing

Useful contributions include reproducible setup fixes, small tested examples, corrected sources and honest benchmark reports. Open an issue or pull request with the reader problem, observed date, exact client/model version, expected result and sanitized evidence.

Use current primary documentation for technical claims. Label work as documented, verified locally, verified live, blocked or experimental. A mocked test or successful login is not a live inference result. For search research, distinguish observed signals from forecast opportunities and unknown volume from zero.

Do not upload credentials, personal verification/billing screens, account identifiers, callback URLs, private event logs or proprietary inputs. Use fictional data. Keep benchmark prompts and outputs intact; create a new dated run for new attempts. Do not silently repair one model's answer before scoring it.

From the repository root:

```sh
python3 -m unittest discover -s amazon-ergo-codex-kit/tests -v
python3 tools/check_repository.py
```

These checks do not call AWS. The demo intentionally has no implementation, so its acceptance tests fail until a model or contributor supplies one. Follow the benchmark README to regrade copied outputs with Playwright.

Describe what changed, why it matters, what you checked and any remaining limits. Keep original material reusable under REUSE.txt; retain notices for third-party material and do not copy vendor documentation wholesale. See [release instructions](docs/maintaining.md) when changing downloadable materials.

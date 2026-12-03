# Cookbook roadmap

This is a maintained learning collection, not a promise that every planned integration already works. Use the [keyword map](research/KEYWORDS-100.md) and [source register](research/SOURCES.md) to prioritize reader needs.

## Shipped in v0.1.0

- Detailed Codex guidebook and creator video plan, with refreshed PDFs and a giveaway ZIP.
- Complete reusable setup skill, profile template, credential-safe helpers and 11 local tests.
- Login, plan and model-access troubleshooting with the actual post-upgrade failure preserved.
- Three fixed experiment prompts and independent graders; six recorded GPT outputs; Ergo remains unscored.
- Fictional expense-summary starter and acceptance tests.
- 100 unique keyword opportunities, with 22 sampled search signals and 78 forecast topics.
- Contribution templates, automated local checks and a documented release process.

## Next: finish the core reader journey

| Priority | Work | Completion evidence |
| --- | --- | --- |
| P0 | Resolve the remaining Ergo authorization issue | A real bounded request returns ERGO_OK |
| P0 | Verify the Codex route and local tool loop | Correct provider/model, file read and follow-up succeed |
| P0 | Run the three Ergo experiments | Original outputs, settings, timing/usage and independent grades |
| P1 | Responses and SDK quickstarts | Minimal runnable example and meaningful error handling |
| P1 | Streaming, structured output and tool calling | Current API support checked; live sample result retained |
| P1 | Claude Code, Kiro and OpenCode guides | Exact client/version/configuration verified separately |
| P1 | Cost worksheet and prompt caching | Current rates, measured usage and explicit assumptions |
| P2 | Self-hosting with upstream vLLM/SGLang recipes | Hardware/runtime requirements; distinguish documented from personally run |
| P2 | Practical recipes: log triage, reconciliation, tests and refactoring | Synthetic fixtures, acceptance criteria and honest failures |

Suggested first-month cadence: consolidate and verify the core in days 1–3; complete live experiments when access is resolved; add client/API guides in week 2; practical recipes in week 3; self-hosting and cost material in week 4. Access-dependent milestones remain blocked until evidence changes.

## Keep the collection valuable

During launch, review official model/tool documentation twice weekly and triage reader questions weekly. Reduce the cadence when stable. No recurring automation is currently configured.

For each addition: identify a concrete reader question; check the primary source; improve an existing canonical guide where possible; reproduce practical steps; record the date and exact versions; label the result **documented**, **verified locally**, **verified live**, **blocked** or **experimental**. Preserve historical experiment evidence.

Review Trends/autocomplete for new topics, but do not treat suggestions as traffic counts. Revisit monthly volumes when post-launch data exists. Use actual Search Console data only for an owned, verified documentation site. Measure working examples, resolved setup issues, corrected stale claims and useful contributions; do not promise rankings.

GitHub Pages can be added once navigation is stable. The repository README and Markdown guides are the initial public homepage and content. Avoid duplicating the same guide in several manually maintained places.

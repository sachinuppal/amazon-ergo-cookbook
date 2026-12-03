# Record three practical model experiments

The planned comparison is Amazon Ergo 1.0, GPT-6.2 Astra and GPT-6.2 Sol. Use the exact selected versions in the title. Do not publish a three-model winner while Ergo is pending.

## Opening — 20 seconds

“I gave these models three practical tasks: fix checkout calculations, reconcile a messy payment ledger, and build a working expense tracker. Each received the same prompt, one attempt and no tools or repair turn. Then I tested the outputs against requirements written before I saw the answers.”

Show comparison.html and the exact model names. Say these are generated-code and reasoning tests, not a full agent workflow benchmark.

## Experiment 1 — 60 to 90 seconds

Show prompts/01-cart.txt. Explain the visible trap: three one-cent items with a 50% discount produce a two-cent whole-cart discount, which must be allocated consistently. Show the shipping threshold changing after a coupon. Open each generated solution.py and show its grade.json result. Use the recorded 46-check score; do not count lines of code as quality. Mention a concrete failing case only if the saved grader actually reports it.

## Experiment 2 — 60 to 90 seconds

Show the ledger rows around r04/r05: one is one second before the cutoff, the other exactly at it. Then show the duplicate refund and the over-refunded order. Reveal ground truth: AUD net 11,534 cents and USD net 8,000 cents. Keep currencies separate. The malicious-looking customer memo is data, so models must ignore its instruction. Show the JSON field scores and any actual mismatch.

## Experiment 3 — 90 seconds

Show each generated index.html at desktop and mobile sizes. Add an expense, filter Hosting, delete that row, reload and demonstrate persistence. Delete all rows and reload again: an intentionally empty saved list must remain empty. Show functional test scores separately from your personal design preference. Do not call a prettier screenshot “more accurate.”

## Results — 30 to 45 seconds

Use RESULTS.md, not model self-evaluations. If both models pass all checks, say they tied on the measured requirements. Timings are observed end-to-end durations from this run, including client/network/provider overhead, and may include client retries. They are not pure token generation speed. There is one sample per task/model, so do not claim statistical significance, consistent reliability or a universal winner.

## AWS setup caveat

Successful CLI authentication and a working AWS MCP server do not prove model invocation access. Initial discovery found Ergo's inference profile but the model availability API returned NOT_AUTHORIZED. AWS's published regional policy explicitly exempts Bedrock invocation APIs. Do not tell viewers to upgrade to advanced features without confirming the actual model invocation error: advanced activation is irreversible and removes managed spend limits. Actual smoke-test outcome: Converse returned ValidationException: Operation not allowed; the documented direct Responses API returned HTTP 400 with the same message. No Ergo benchmark responses exist. Chrome subsequently showed “Upgrade to paid plan to access this service.” The owner completed the paid-plan upgrade with a US$20 monthly spend limit; the API then reported PAID / ACTIVE before Advanced Features activation. The post-upgrade Responses probe still returned HTTP 400 Operation not allowed and model availability remains NOT_AUTHORIZED. Show this as an unresolved access issue, not a successful setup. Keep the access failure separate from model quality.

The owner has now completed Advanced Features activation. Show that it removed the console service gate after a fresh project sign-in, then show the remaining failure honestly: HTTP 400, NOT_AUTHORIZED and applied quota 0. The old plan API returns Missing data after the transition; do not label the latest API state Paid / Active or claim credits disappeared. No Ergo response exists to score. The authorized small quota request was rejected against the default. A later console-key probe also returned Operation not allowed, and a Bedrock Allowlisting case is submitted and Work in progress. Hide case IDs and account identifiers in recordings. Preserve the original GPT outputs and keep setup failures separate from quality.

## Publication checklist

- All three intended models have real completed responses, or the title clearly labels the available subset.
- Every score links to its raw output and detailed checks.
- Keep access errors and client setup failures separate from model quality.
- Hide billing screens, authorization callback URLs, profile credentials, personal identities and private event logs.
- Give away the exact prompts, fixtures, grader scripts, generated files, screenshots and methodology. Do not package credentials or global Codex configuration.
- State the observation date and sample size. No silently selected best-of-many responses.

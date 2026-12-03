# Recorded comparison results

One response per model/task; no repair turns. Setup/access failures are not quality scores.

| Task | Model | Checks passed | Elapsed seconds |
| --- | --- | ---: | ---: |
| Fix the shopping cart | Amazon Ergo 1.0 | not_run_access_error | — |
| Fix the shopping cart | GPT-6.2 Astra | 46/46 | 31.846 |
| Fix the shopping cart | GPT-6.2 Sol | 46/46 | 30.954 |
| Reconcile the ledger | Amazon Ergo 1.0 | not_run_access_error | — |
| Reconcile the ledger | GPT-6.2 Astra | 26/26 | 11.352 |
| Reconcile the ledger | GPT-6.2 Sol | 26/26 | 12.343 |
| Build Launch Budget | Amazon Ergo 1.0 | not_run_access_error | — |
| Build Launch Budget | GPT-6.2 Astra | 4/21 | 116.054 |
| Build Launch Budget | GPT-6.2 Sol | 21/21 | 142.842 |

Scores measure the automated requirements only. Interface appearance should be judged separately from the screenshots and live interaction. Different transports, client overhead, retries, caching and provider load prevent these timings from establishing model-speed rankings. A single sample cannot establish reliability or a general winner.

The project is PAID / ACTIVE, but the live Bedrock console now explicitly requires advanced features. Ergo authorization is NOT_AUTHORIZED and its applied global token quota is zero (AWS default: 10,000,000 per minute). Activation is irreversible and removes spend limits; the owner decision is pending. No new inference request was sent with these prerequisites unresolved. Ergo has no benchmark output or quality score. See aws-advanced-access-check.json; historical probes remain preserved.

## Interpretation

Astra and Sol tied on the cart and ledger checks. Astra’s interface contains duplicate DOM IDs (spent, filter, reset) shared by SVG symbols and interactive elements. Its JavaScript targets the symbols, leaving the visible spent value blank and the ledger empty. Many failed checks cascade from this root cause; they are not 17 independent defects. The original generated output is preserved.

Sol passed all measured functional checks. Visual inspection still found its total-spent number wrapping onto a second line at 390px width. Functional test success does not establish visual polish.

The mobile-initial.png screenshots use fresh browser storage. mobile.png records the state after the interaction test sequence; Astra’s broken reset means that state differs from its initial state.

## Notable failures

- GPT-6.2 Astra / Build Launch Budget: initial seeded rows — Expected 3 rows
- GPT-6.2 Astra / Build Launch Budget: initial spend — Expected 200.00
- GPT-6.2 Astra / Build Launch Budget: add and decimal arithmetic — New expense missing
- GPT-6.2 Astra / Build Launch Budget: persistence on reload — Did not persist
- GPT-6.2 Astra / Build Launch Budget: filter rows only — Wrong filtered count
- GPT-6.2 Astra / Build Launch Budget: delete filtered expense — locator.click: Timeout 2500ms exceeded.
Call log:
[2m  - waiting for getByTestId('expense-row').first().getByTestId('delete-expense')[22m

- GPT-6.2 Astra / Build Launch Budget: reset restores state and filter — Reset rows
- GPT-6.2 Astra / Build Launch Budget: reject blank name — Invalid expense accepted
- GPT-6.2 Astra / Build Launch Budget: reject zero amount — Invalid expense accepted
- GPT-6.2 Astra / Build Launch Budget: reject negative amount — Invalid expense accepted
- GPT-6.2 Astra / Build Launch Budget: reject three decimals — Invalid expense accepted
- GPT-6.2 Astra / Build Launch Budget: name safely rendered as text — Name should be accepted as text
- GPT-6.2 Astra / Build Launch Budget: over-budget arithmetic — Wrong over-budget summary
- GPT-6.2 Astra / Build Launch Budget: empty list remains empty after reload — locator.click: Timeout 2500ms exceeded.
Call log:
[2m  - waiting for getByTestId('expense-row').first().getByTestId('delete-expense')[22m

- GPT-6.2 Astra / Build Launch Budget: keyboard submission and trimmed name — Keyboard submission failed
- GPT-6.2 Astra / Build Launch Budget: reject nonnumeric amount — Nonnumeric amount accepted
- GPT-6.2 Astra / Build Launch Budget: inputs have accessible labels — Missing label: filter-category

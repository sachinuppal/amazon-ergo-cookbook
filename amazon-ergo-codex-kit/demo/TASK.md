# Expense summary demo

Build `expenses.py` using only the Python standard library. Do not edit the supplied input or acceptance tests.

Command: `python3 expenses.py transactions.csv --output summary.json` (Windows: `py -3`). Read CSV columns `date,category,amount`. Write JSON with exactly `transaction_count` (integer), `totals_by_category` (object of numeric amounts), and `total` (number). Use decimal arithmetic internally to avoid accumulation errors. The sample has six transactions, Food 25.00, Travel 25.00, Software 30.00, total 80.00.

Require all three headers. Reject blank categories, missing amounts, negative amounts, nonnumeric amounts and nonfinite amounts. Return a nonzero exit status with a concise error, and do not create or replace the output on invalid input. An empty CSV with valid headers produces count 0, empty category totals and total 0. Input rows may contain extra columns. Do not fetch packages or access the network.

Run `python3 -m unittest -v test_acceptance.py`. Then run the sample command and inspect `summary.json`. Report the commands, actual result and any limitation.

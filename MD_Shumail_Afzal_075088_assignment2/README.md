# Assignment 2 | E-commerce analytics
Md Shumail Afzal | 075088

Source: supplied Ecommerce_MongoDB archive, dataset/orders.csv; synthetic generator generate_dataset.py (seed 42). No external company or licence is claimed; confirm instructor acceptance and permission before public redistribution. Confirm this dataset differs from Assignment 1.

## Run
1. In Compass or Atlas create ecommerce_db.orders_raw and import dataset/orders.csv once into an empty collection. Blank actual_days must be null or empty. Do not import orders_clean.csv as raw again.
2. In mongosh connected to that database run `load('queries/01_clean.js')` from this directory. Expected raw=600, clean=600, duplicates=[], invalid=0. Stop if checks fail.
3. Run `load('queries/02_analysis.js')`. Compare printed results to verification/expected_results.json (allow floating-point rounding). Scripts overwrite clean and named result collections, not raw.
4. Run `python verification/verify_assignment2.py` for independent CSV validation and reconciliation. MongoDB execution has not been performed here; capture your actual shell output before submission.

## Model and metrics
One flat document per order; no joins or customer/carrier identifiers. Raw and clean collections separate provenance from typed data. CSV clean export preserves intentional blanks; MongoDB converts these to null. Late rate = late delivered orders / delivered orders with valid durations. Cancellation rate = cancelled / all orders in category. Revenue = delivered gross order value, not profit or cash receipts. Cancelled value is potential order value, not proven recoverable revenue. All dates and cities included; months based on order date. Rankings use descending observed rates or revenue, no arbitrary thresholds.

## Deliverables
Report PDF, data dictionary, source and clean CSV, cleaning and analysis scripts, independent expected results, optional original dashboard preview (not live). The original verifier and dashboard are retained as legacy reference; use verify_assignment2.py for current results.

## AI disclosure
ChatGPT assisted with restructuring, query drafting, validation code, analysis and report writing. Student must review, execute MongoDB queries, verify outputs and disclose any additional AI use.

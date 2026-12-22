# Blinkit Delivery SLA Diagnostic | Synthetic Decision Pack

This is an educational simulation, not operational data from Blinkit. All results are computed from the provided seeded generator. Parts A–C are executable and their outputs are committed. Part D chat transcripts require real browser runs by the submitting student; **do not submit the placeholders as completed evidence**.

## Reproduce from repository root

Use Python 3.9+ and run in this exact order:

```sh
python3 -m pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

Do not run scripts from inside `code/`. `data/` is generated locally and excluded from version control. Commit all text files and outputs, not `data/`.

## Raw fingerprint

```
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Cleaning decisions

1. Exact duplicates are removed, keeping the first row, to avoid double-counting an order.
2. Defects are counted before corrections so their original incidence remains auditable.
3. Cluster and category spelling variants are mapped to canonical labels so aggregates are comparable.
4. Impossible values are replaced with valid-column medians, which resist extreme typing errors; **delivery median 9.0000 and distance median 1.8000 were computed on the de-duplicated data before either replacement**.
5. Blank delivery times are dropped, not imputed, because SLA status cannot be observed.
6. Date, hour, band and binary flags are derived deterministically for consistent reporting.

The SLA is delivery_min <= 10; exactly 10 minutes is on time. The stricter < 10 definition is a guardrail.

## Navigation

- `outputs/part_a_results.txt`, `docs/kpi_tree.md`, `docs/data_dictionary.md`: data foundation.
- `outputs/part_b_results.txt`, `outputs/part_b_*_table.csv`, `docs/part_b_findings.md`: diagnostics and Welch tests.
- `outputs/part_c_results.txt`, `outputs/part_c_*.csv`, `docs/part_c_findings.md`: regression and prioritization.
- `agent/agent_spec.md`, `agent/grounding_pack.md`: assistant instructions and sourced facts.
- `agent/baseline_run.md`, `agent/run_1.md`, `agent/verification_log.md`: **student must complete real assistant runs and verification**.
- `docs/chart_spec.md`, `docs/executive_memo.md`: decision communication.

## AI assistance disclosure

Microsoft Copilot assisted with drafting the analysis scripts and written materials. The scripts were executed on the seeded synthetic dataset to produce the committed numerical outputs. The submitting student must review, understand and independently verify the code and finish Part D's real chat runs.

# Grounding facts (synthetic only)

| Fact | Value | Source file |
|---|---|---|
| Clean analyzed orders | 8734 | `outputs/part_a_results.txt` |
| On-time <=10 rate | 77.9025% | `outputs/part_a_results.txt` |
| Strict <10 rate | 65.0905% | `outputs/part_a_results.txt` |
| Missing delivery times | 266 | `outputs/part_a_results.txt` |
| Worst cell | Andheri | Evening at 8.2627% | `outputs/part_b_results.txt` |
| Second worst cell | Koramangala | Evening at 30.5785% | `outputs/part_b_results.txt` |
| Third worst cell | Whitefield | Lunch at 51.4986% | `outputs/part_b_results.txt` |
| Test 1 one-sided p | 0.0000 | `outputs/part_b_results.txt` |
| Test 2 one-sided p | 0.2697 | `outputs/part_b_results.txt` |
| Final model R² | 0.6790 | `outputs/part_c_results.txt` |
| Largest modeled savings | shorter_radius_0_5km = 9028.5037 minutes | `outputs/part_c_results.txt` |
| Second modeled savings | evening_peak_capacity = 7017.7456 minutes | `outputs/part_c_results.txt` |
| Third modeled savings | fruits_veg_picking = 2960.5123 minutes | `outputs/part_c_results.txt` |
| Flagged residual cluster | Andheri; top residual 0.9345 minutes | `outputs/part_c_results.txt` |

## Decision guidelines

1. Rank modeled minutes saved separately from practical rollout priority; explain any change in order.
2. Use alpha 0.05 for the specified one-sided Welch tests; a non-significant test does not establish equality.
3. A selected-worst-cell p-value is vulnerable to selection bias; validate on new weeks.
4. A regression coefficient is an association conditional on included variables, not a proven intervention effect.
5. Preserve strict SLA, median minutes and blank-rate guardrails while testing improvements.
6. Do not infer real Blinkit performance from this synthetic simulation.

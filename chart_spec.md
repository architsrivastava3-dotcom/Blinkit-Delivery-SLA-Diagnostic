# Chart specifications (no image deliverables)

## 1. Cluster × band bottleneck bars

**Question:** Which eligible cluster-hour bands miss the 10-minute promise most? **Type/rule:** Horizontal bar chart, comparison of categorical rates. Y-axis: cluster | band; X-axis: on-time orders (%). Zero baseline required for bar length to avoid exaggerated differences (lie factor >1). Colour: colour-blind-safe muted hue per city, with darker saturation for lower rates; no rainbow. Only cells with >=150 orders.

| Cell | Orders | On-time % |
|---|---:|---:|
| Andheri | Evening | 472 | 8.2627 |
| Koramangala | Evening | 484 | 30.5785 |
| Whitefield | Lunch | 367 | 51.4986 |
| Powai | Evening | 466 | 70.1717 |
| HSR Layout | Evening | 458 | 72.0524 |
| Thane | Evening | 452 | 73.0088 |
| Whitefield | Evening | 425 | 75.5294 |
| HSR Layout | Morning | 306 | 89.5425 |
| Thane | Morning | 338 | 89.9408 |
| Thane | Lunch | 379 | 90.2375 |
| Powai | Afternoon | 278 | 90.2878 |
| Powai | Lunch | 378 | 90.4762 |
| Koramangala | Lunch | 397 | 90.9320 |
| Whitefield | Afternoon | 314 | 91.0828 |
| HSR Layout | Lunch | 374 | 91.4439 |
| Whitefield | Morning | 341 | 91.4956 |
| Thane | Afternoon | 280 | 91.7857 |
| Andheri | Afternoon | 317 | 91.7981 |
| HSR Layout | Afternoon | 318 | 91.8239 |
| Andheri | Morning | 297 | 91.9192 |
| Andheri | Lunch | 377 | 92.0424 |
| Powai | Morning | 315 | 92.0635 |
| Koramangala | Morning | 317 | 92.4290 |
| Koramangala | Afternoon | 284 | 92.6056 |

## 2. Time-band SLA comparison

**Question:** How does on-time performance vary by time band? **Type/rule:** Ordered categorical column chart, comparison. X-axis: Morning, Lunch, Afternoon, Evening; Y-axis: on-time orders (%). Zero baseline is mandatory for columns. Use one colour-blind-friendly blue hue, darker saturation for worse performance, no rainbow.

| Band | Orders | On-time % |
|---|---:|---:|
| Evening | 2757 | 54.2256 |
| Lunch | 2272 | 84.6391 |
| Morning | 1914 | 91.2226 |
| Afternoon | 1791 | 91.5690 |

## 3. Modeled four-week minutes saved

**Question:** Which interventions offer the largest modeled savings? **Type/rule:** Horizontal bars, comparison. Y-axis: fix candidate; X-axis: estimated minutes saved over four weeks (minutes). Zero baseline is mandatory to avoid visually inflating small differences. Use a colour-blind-safe sequential teal scale ordered by magnitude, no rainbow. Values are scenarios, not proven outcomes.

| Fix | Estimated minutes saved |
|---|---:|
| shorter_radius_0_5km | 9028.5037 |
| evening_peak_capacity | 7017.7456 |
| fruits_veg_picking | 2960.5123 |

## Dashboard layout

Use a tiled layout: the cluster-band comparison spans the upper area; time-band performance and fix sizing sit below. Selecting a cluster-band bar filters a supporting detail view, but does not silently recalculate the fixed, global regression scenarios. Provide a city selector (Mumbai / Bengaluru / All), with a clear note that the fix scenarios remain full-sample estimates unless the model is explicitly refitted. Display counts and the <=10 SLA definition prominently.

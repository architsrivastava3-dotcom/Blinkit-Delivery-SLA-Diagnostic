# KPI tree | descriptive, synthetic four-week sample

- **North Star: on-time delivery rate**, mean(`on_time`) × 100 = **77.9025%**. Owner: Regional Operations Director. Higher is better.
  - **Evening peak exposure:** `evening_peak_orders / rows_clean × 100` = 2757 / 8734 × 100 = **31.5663%**. Owner: Workforce Scheduling Lead. More evening exposure can reduce SLA performance without extra capacity.
  - **Fruits and vegetables exposure:** `fruits_veg_orders / rows_clean × 100` = 1891 / 8734 × 100 = **21.6510%**. Owner: Picking Operations Lead. More complex picking can lengthen fulfillment.
  - **Mean delivery minutes:** mean(`delivery_min`) = **8.7362 min**. Owner: Last-Mile Operations Lead. Reducing mean duration generally increases the fraction at or below 10 minutes.
  - **Daily volume:** `rows_clean / distinct_order_dates` = 8734 / 28 = **311.9286 orders/day**. Owner: Capacity Planning Lead. Demand spikes can strain service capacity.
- **Guardrails**
  - **Strict SLA:** mean(`on_time_strict`) × 100 = **65.0905%**. Owner: Quality Assurance Lead. Improving the <=10 metric by shifting orders to exactly 10 could mask deterioration under <10.
  - **Median duration:** median(`delivery_min`) = **9.0000 min**. Owner: Fulfillment Performance Lead. Targeted fixes could improve threshold compliance while slowing typical orders.
  - **Blank delivery share:** `blank_delivery_min / rows_after_dedupe × 100` = 266 / 9000 × 100 = **2.9556%**. Owner: Data Quality Lead. Better reported SLA can be an artefact of missing slow deliveries.

This tree is **descriptive**, reporting what happened; Part C adds model-based explanatory associations and prescriptive candidates, not proven causal effects.

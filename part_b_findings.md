# Part B | Bottlenecks and tests

The three worst cluster-band cells are **Andheri | Evening (8.2627%)**, **Koramangala | Evening (30.5785%)** and **Whitefield | Lunch (51.4986%)**. The fourth is Powai | Evening at 70.1717%, respectively **61.9090**, **39.5932** and **18.6731 percentage points** higher. The three worst cells contain 1323 orders. The weakest overall band is Evening (54.2256%), category Fruits & Vegetables (62.8239%) and cluster Andheri (64.9351%). A cluster-only average hides the especially poor Andheri evening cell and Whitefield lunch cell.

The agreed rule is `delivery_min <= 10`: **77.9025%** versus the strict `< 10` reading **65.0905%**. Orders at exactly 10 minutes change status depending on the definition, so the boundary must be explicit.

**Test 1**, one-sided Welch, alpha = 0.05: H0: mean(other orders) >= mean(bottleneck orders); H1: mean(other orders) < mean(bottleneck orders). Means 8.1374 versus 12.0907 minutes, t=-52.8482, df=1676.2445, printed p=0.0000; reject H0: **yes**. A Type I error would falsely conclude the selected cells are slower and divert investment. This p-value overstates independent evidence because the cells were selected for looking worst on the same sample (post-selection bias).

**Test 2**, one-sided Welch, alpha = 0.05: H0: mean(Thane) >= mean(Powai); H1: mean(Thane) < mean(Powai). Means 8.2602 versus 8.3104 minutes, t=-0.6139, df=2882.7790, p=0.2697; reject H0: **no**. Failure to reject is not proof of equal means. A Type II error would miss a true Thane advantage over Powai.

These cell patterns identify **where**, not **why**: an unobserved queue backlog, staffing change or traffic disruption could cause both peak exposure and longer deliveries. Correlation does not establish causation.

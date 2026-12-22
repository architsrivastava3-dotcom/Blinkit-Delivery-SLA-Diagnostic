# Part C | Model and decision

## Priorities

1. **Evening peak capacity**, estimated **7017.7456 minutes** saved in four weeks, targets Andheri | Evening and Koramangala | Evening. Prioritize first despite ranking second by modeled minutes because the worst SLA cells are concentrated here and a targeted capacity experiment is operationally testable.
2. **Shorter delivery radius by 0.5 km**, estimated **9028.5037 minutes**, addresses delivery travel across clusters. This ranks first by theoretical minutes but second operationally because radius changes may reduce customer coverage and order mix.
3. **Fruits-and-vegetables picking**, estimated **2960.5123 minutes**, targets the weakest category (62.8239% on time).

Pure modeled minutes ranking is shorter_radius_0_5km, evening_peak_capacity, fruits_veg_picking; these savings are coefficient-based counterfactual scenarios, not measured intervention impacts, and must not be added as if independent.

## Model interpretation

The riders-to-evening correlation is -0.9607, exceeding the absolute 0.70 collinearity warning threshold; items versus distance correlation is -0.0158. The full five-predictor model R² is 0.6792, with evening coefficient 2.7852 and a counterintuitive positive rider coefficient 0.2662. The rider ratio follows demand and is strongly collinear with evening peak; the positive coefficient does **not** mean extra riders cause delays. Dropping it produces the four-predictor final model R² 0.6790 on 8734 orders. Coefficients: items 0.3472, distance 2.0674, evening 2.5454, fruits/veg 1.5656 minutes per unit, conditional on other included predictors.

The residual check flags **Andheri**. Top residual is Andheri at **+0.9345 minutes** on average, above the +0.5-minute threshold; cluster-specific queueing or another omitted driver remains unexplained.

## Randomized test of first fix

Randomize comparable dark-store evening shifts (not individual orders sharing riders) into added rider-capacity treatment and business-as-usual control, stratified by cluster and weekday. Primary metric: proportion of orders delivered <=10 minutes; monitor strict SLA, median minutes and blank-rate guardrails. H0: treatment on-time rate <= control; H1: treatment rate > control; alpha = 0.05, pre-register sample size and analysis before rollout. Track actual rider availability and demand. Because the regression is observational, its evening coefficient does not prove capacity will remove the delay; cluster-specific congestion could be the true cause.

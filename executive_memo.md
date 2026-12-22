# Memo | 22 December 2026

**To:** Regional Operations Director  
**Subject:** Where to intervene in the synthetic 10-minute SLA

**Problem.** The four-week sample has 8734 analyzable orders, but only 77.9025% arrive within 10 minutes. A city-wide average conceals the operational hotspots.

**Challenge.** We removed 60 exact duplicates, found 266 blank delivery times and replaced 23 impossible durations and 42 impossible distances using precomputed valid medians. The weakest cells are Andheri | Evening (8.2627%), Koramangala | Evening (30.5785%) and Whitefield | Lunch (51.4986%). Their selected-sample statistical test overstates independent evidence. **Cause unknown.**

**Resolution.** Pilot evening rider capacity first, targeting the two worst evening cells; the model suggests 7017.7456 four-week minutes saved. Next assess a 0.5 km radius reduction (9028.5037 modeled minutes), protecting coverage. Third, improve fruits-and-vegetables picking (2960.5123 modeled minutes). Although radius ranks first by theoretical savings, capacity is more directly testable against the worst SLA cells. The model leaves an unexplained 0.9345-minute mean residual in Andheri; a local queue effect could change priorities.

**Next step:** Fleet Planning Lead to preregister a cluster-stratified evening-shift A/B capacity trial by **5 January 2027**, monitoring <=10-minute SLA, strict SLA, median minutes and missing data. Do not treat modeled minutes as realized savings.

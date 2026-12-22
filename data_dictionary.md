# Raw data dictionary

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| orders_raw.csv | `order_id` | Order identifier | integer | Data Engineering | 60 exact duplicate rows can repeat an order |
| orders_raw.csv | `store_id` | Serving dark store | integer 1–12 | Store Master Data | Wrong store-to-cluster mapping misattributes delay |
| orders_raw.csv | `cluster` | Dark-store cluster | six canonical names | Regional Operations | 17 raw spellings versus 6 canonical names fragment comparisons |
| orders_raw.csv | `city` | Operating city | Mumbai; Bengaluru | Regional Operations | City-wide average hides cluster-hour variation |
| orders_raw.csv | `category` | Order product category | five canonical categories | Catalog Operations | 10 raw spellings versus 5 canonical categories fragment picking analysis |
| orders_raw.csv | `order_ts` | Order timestamp | YYYY-MM-DD HH:MM:SS | Order Platform | Timezone or timestamp errors assign the wrong demand band |
| orders_raw.csv | `items` | Number of items | integer count | Picking Operations | Item count does not measure item-level picking difficulty |
| orders_raw.csv | `distance_km` | Store-to-customer distance | km | Routing Operations | 42 distances >10 km indicate wrong units |
| orders_raw.csv | `riders_per_open_order` | Riders available per open order | ratio | Fleet Planning | Demand-dependent ratio confounds interpretation of staffing effects |
| orders_raw.csv | `delivery_min` | Order-to-delivery duration | minutes | Delivery Telemetry | 266 blanks and 23 durations >90 minutes |

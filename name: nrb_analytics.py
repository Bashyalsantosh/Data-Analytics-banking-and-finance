name: nrb_analytics
version: "1.0.0"
profile: nrb
model-paths: ["models"]
macro-paths: ["macros"]
test-paths: ["tests"]

models:
  nrb_analytics:
    silver: { +materialized: view,  +schema: silver }
    gold:   { +materialized: table, +schema: gold }
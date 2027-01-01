# Analytics Pipeline
Builds `fct_orders` from raw orders/customers and seeds, then validates YAML schema tests (`not_null`, `accepted_values`).
`fct_orders.region` maps `billing_country` to a region via `seeds/country_region.csv` (`OTHER` if unmapped).
Run `python3 -m unittest discover -s tests -v`.

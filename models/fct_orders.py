import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_csv(rel_path: str) -> list[dict]:
    with open(ROOT / rel_path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_country_region() -> dict:
    return {
        r["country_code"].strip().upper(): r["region"].strip()
        for r in load_csv("seeds/country_region.csv")
    }


def region_for(country, mapping: dict) -> str:
    key = (country or "").strip().upper()
    return mapping.get(key) or "OTHER"


def build_fct_orders() -> list[dict]:
    orders = load_csv("data/raw_orders.csv")
    mapping = load_country_region()
    customers = {c["customer_id"]: c for c in load_csv("data/raw_customers.csv")}
    rows = []
    for o in orders:
        cust = customers[o["customer_id"]]
        rows.append({
            "order_id": o["order_id"],
            "customer_id": o["customer_id"],
            "billing_country": cust["billing_country"],
            "amount_usd": float(o["amount_usd"]),
            "order_date": o["order_date"],
            "region": region_for(cust["billing_country"], mapping),
        })
    return rows

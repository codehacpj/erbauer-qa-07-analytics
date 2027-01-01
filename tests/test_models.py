import json
import pathlib
import unittest
from models.fct_orders import build_fct_orders, region_for

ROOT = pathlib.Path(__file__).resolve().parents[1]


class AnalyticsModelTests(unittest.TestCase):
    def test_fct_orders_row_count(self):
        rows = build_fct_orders()
        self.assertEqual(len(rows), 5)

    def test_schema_assertions(self):
        schema = json.loads((ROOT / "models/schema.json").read_text())
        model = next(m for m in schema["models"] if m["name"] == "fct_orders")
        rows = build_fct_orders()
        for col in model["columns"]:
            name = col["name"]
            for t in col.get("tests", []):
                if t == "not_null":
                    for r in rows:
                        self.assertIn(name, r, f"Missing column {name}")
                        self.assertIsNotNone(r[name], f"Null value in {name}")
                        self.assertNotEqual(str(r[name]).strip(), "", f"Blank value in {name}")
                elif isinstance(t, dict) and "accepted_values" in t:
                    allowed = set(t["accepted_values"])
                    for r in rows:
                        self.assertIn(r[name], allowed, f"Unexpected {name}={r[name]}")

    def test_region_mapping(self):
        rows = {r["customer_id"]: r["region"] for r in build_fct_orders()}
        self.assertEqual(
            rows,
            {"c_1": "NA", "c_2": "EMEA", "c_3": "APAC", "c_4": "NA", "c_5": "APAC"},
        )
        mapping = {"US": "NA"}
        self.assertEqual(region_for("XX", mapping), "OTHER")
        self.assertEqual(region_for("", mapping), "OTHER")
        self.assertEqual(region_for(None, mapping), "OTHER")
        self.assertEqual(region_for(" us ", mapping), "NA")


if __name__ == "__main__":
    unittest.main()

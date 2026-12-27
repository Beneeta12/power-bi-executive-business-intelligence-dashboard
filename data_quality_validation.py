"""Validate the repository's synthetic Aurelia Mercantile CSV dataset.

Run from the repository root:
    python data_quality_validation.py

Requires: pandas
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
sales = pd.read_csv(ROOT / "Sales.csv", parse_dates=["OrderDate"])
customers = pd.read_csv(ROOT / "Customers.csv", dtype={"CustomerID": "string"})
products = pd.read_csv(ROOT / "Products.csv", dtype={"ProductID": "string"})
sales["CustomerID"] = sales["CustomerID"].astype("string")
sales["ProductID"] = sales["ProductID"].astype("string")

checks = {
    "Sales has rows": len(sales) > 0,
    "OrderID is unique": sales["OrderID"].is_unique,
    "Sales OrderDate has no nulls": sales["OrderDate"].notna().all(),
    "Sales has no null foreign keys": sales[["CustomerID", "ProductID"]].notna().all().all(),
    "All Sales CustomerIDs exist": sales["CustomerID"].isin(customers["CustomerID"]).all(),
    "All Sales ProductIDs exist": sales["ProductID"].isin(products["ProductID"]).all(),
    "CustomerID is unique in Customers": customers["CustomerID"].is_unique,
    "ProductID is unique in Products": products["ProductID"].is_unique,
    "Quantity is positive": (sales["Quantity"] > 0).all(),
    "Sales is non-negative": (sales["Sales"] >= 0).all(),
    "Profit is numeric": pd.api.types.is_numeric_dtype(sales["Profit"]),
    "Discount is between 0 and 1": sales["Discount"].between(0, 1).all(),
}

print("AURELIA MERCANTILE — DATA QUALITY REPORT")
print("=" * 48)
for label, passed in checks.items():
    print(f"[{'PASS' if passed else 'FAIL'}] {label}")

print("\nROW COUNTS")
print(f"Sales: {len(sales):,}")
print(f"Customers: {len(customers):,}")
print(f"Products: {len(products):,}")

print("\nDATE RANGE")
print(f"{sales['OrderDate'].min().date()} to {sales['OrderDate'].max().date()}")

print("\nRECONCILIATION TOTALS")
print(f"Total Sales: ₹{sales['Sales'].sum():,.2f}")
print(f"Total Profit: ₹{sales['Profit'].sum():,.2f}")
print(f"Distinct Orders: {sales['OrderID'].nunique():,}")
print(f"Profit Margin: {sales['Profit'].sum() / sales['Sales'].sum():.2%}")

failed = [label for label, passed in checks.items() if not passed]
if failed:
    raise SystemExit(f"\nValidation failed: {len(failed)} check(s). Review the source data.")
print("\nAll validation checks passed.")

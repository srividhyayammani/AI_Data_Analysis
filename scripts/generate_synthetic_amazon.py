"""Generate a deterministic, fictional Amazon-style CSV for dashboard testing."""
from __future__ import annotations

import csv
import random
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "data" / "synthetic_amazon_sample.csv"
PRODUCTS = [
    ("Wireless Bluetooth Headphones", "Electronics", 2499, 1299),
    ("Stainless Steel Water Bottle", "Home & Kitchen", 899, 499),
    ("USB-C Fast Charging Cable", "Electronics", 799, 299),
    ("Cotton Casual T-Shirt", "Clothing", 1199, 699),
    ("Non-stick Frying Pan", "Home & Kitchen", 1599, 999),
    ("Fitness Resistance Bands", "Sports", 999, 449),
    ("LED Desk Lamp", "Home & Kitchen", 1899, 1099),
    ("Notebook Set", "Office Products", 499, 249),
    ("Phone Protective Case", "Accessories", 699, 349),
    ("Running Sports Shoes", "Shoes", 3299, 1999),
]


def main() -> None:
    rng = random.Random(42)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "product_id", "product_name", "category", "discounted_price",
        "actual_price", "discount_percentage", "rating", "rating_count",
        "about_product", "record_type",
    ]
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for index in range(1, 251):
            name, category, actual, discounted = rng.choice(PRODUCTS)
            actual = max(199, actual + rng.randint(-150, 250))
            discounted = min(actual, max(99, discounted + rng.randint(-100, 100)))
            discount = round((actual - discounted) / actual * 100, 1)
            writer.writerow({
                "product_id": f"SYN-{index:04d}",
                "product_name": name,
                "category": category,
                "discounted_price": f"₹{discounted:,.2f}",
                "actual_price": f"₹{actual:,.2f}",
                "discount_percentage": discount,
                "rating": round(rng.uniform(3.0, 5.0), 1),
                "rating_count": rng.randint(15, 5000),
                "about_product": "Fictional sample description for dashboard testing.",
                "record_type": "SYNTHETIC_NOT_REAL",
            })
    print(f"Created {OUTPUT} with 250 synthetic rows.")


if __name__ == "__main__":
    main()

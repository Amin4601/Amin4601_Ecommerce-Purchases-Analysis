#!/usr/bin/env python3
"""Create a deterministic, privacy-safe synthetic e-commerce dataset."""
import csv
import random
from pathlib import Path

rng = random.Random(4601)
jobs = ["Data Analyst", "Software Engineer", "Teacher", "Nurse", "Marketing Manager",
        "Accountant", "Designer", "Researcher", "Consultant", "Sales Associate"]
languages = ["en", "es", "fr", "de", "it", "pt", "nl", "ja", "zh"]
providers = ["Visa", "Mastercard", "American Express", "Discover", "JCB", "Diners Club"]
lots = [f"{rng.randint(10, 99)} {rng.choice(['WT', 'RT', 'QZ', 'LM', 'BK'])}" for _ in range(120)]
fields = ["Lot", "AM or PM", "CC Provider", "CC Exp Date", "Job", "Language", "Purchase Price"]
out = Path(__file__).with_name("ecommerce_purchases.csv")
with out.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    for _ in range(10_000):
        month = rng.randint(1, 12)
        year = rng.randint(26, 30)
        writer.writerow({
            "Lot": rng.choice(lots),
            "AM or PM": rng.choice(["AM", "PM"]),
            "CC Provider": rng.choice(providers),
            "CC Exp Date": f"{month:02d}/{year:02d}",
            "Job": rng.choice(jobs),
            "Language": rng.choices(languages, weights=[45, 12, 8, 7, 6, 5, 4, 3, 3])[0],
            "Purchase Price": f"{rng.uniform(0, 99.99):.2f}",
        })
print(f"Generated {out} with 10,000 synthetic rows.")

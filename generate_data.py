"""Generate synthetic sample data for the UzAutoMotors project.

The values are randomly generated for the course project and are NOT real company data.
"""
import csv
import random
from datetime import date, timedelta

random.seed(42)  # same data on every run

# model -> base price in USD
MODELS = {"Damas": 8000, "Labo": 8500, "Cobalt": 12500, "Lacetti": 14500, "Onix": 16500, "Tracker": 20000}
CITIES = ["Tashkent", "Samarkand", "Bukhara", "Andijan", "Namangan", "Fergana", "Nukus", "Karshi"]
PAYMENTS = ["Cash", "Bank Loan", "Installment", "Leasing"]
START = date(2025, 1, 1)


def random_dates(n):
    """Return n random dates of 2025 in chronological order."""
    return sorted(START + timedelta(days=random.randrange(365)) for _ in range(n))


# CSV 1 - Production department: 6 columns, 200 rows
with open("production.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["batch_id", "production_date", "model", "units_produced", "defect_rate_pct", "quality_passed"])
    for i, day in enumerate(random_dates(200), start=1):
        defect_rate = round(random.uniform(0.2, 4.0), 2)
        writer.writerow([1000 + i, day, random.choice(list(MODELS)), random.randint(40, 320),
                         defect_rate, defect_rate < 3.0])

# CSV 2 - Sales & Marketing department: 7 columns, 300 rows
with open("sales.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["sale_id", "sale_date", "dealer_city", "model", "customer_age", "payment_method", "price_usd"])
    for i, day in enumerate(random_dates(300), start=1):
        model = random.choice(list(MODELS))
        price = round(MODELS[model] * random.uniform(0.95, 1.15), 2)
        writer.writerow([5000 + i, day, random.choice(CITIES), model, random.randint(21, 68),
                         random.choice(PAYMENTS), price])

print("Created production.csv (200 rows) and sales.csv (300 rows)")

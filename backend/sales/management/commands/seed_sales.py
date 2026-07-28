"""
Management command: seed_sales
Usage: python manage.py seed_sales

Seeds ~175 randomized Sale rows into the database, clearing existing data first.
"""
import random
from datetime import date, timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand

from sales.models import Sale

PRODUCTS = [
    ("Laptop", "Electronics"),
    ("Smartphone", "Electronics"),
    ("Headphones", "Electronics"),
    ("T-Shirt", "Clothing"),
    ("Jeans", "Clothing"),
    ("Sneakers", "Clothing"),
    ("Coffee Maker", "Home"),
    ("Blender", "Home"),
    ("Yoga Mat", "Sports"),
    ("Dumbbells", "Sports"),
]

REGIONS = ["North", "South", "East", "West"]

UNIT_PRICES = {
    "Laptop": Decimal("999.99"),
    "Smartphone": Decimal("699.99"),
    "Headphones": Decimal("149.99"),
    "T-Shirt": Decimal("19.99"),
    "Jeans": Decimal("49.99"),
    "Sneakers": Decimal("89.99"),
    "Coffee Maker": Decimal("79.99"),
    "Blender": Decimal("59.99"),
    "Yoga Mat": Decimal("34.99"),
    "Dumbbells": Decimal("44.99"),
}


def random_date(start: date, end: date) -> date:
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))


class Command(BaseCommand):
    help = "Seed the database with ~175 sample Sale rows."

    def handle(self, *args, **options):
        Sale.objects.all().delete()
        self.stdout.write("Cleared existing sales.")

        today = date.today()
        start = today - timedelta(days=365)

        rows = []
        for _ in range(175):
            product, category = random.choice(PRODUCTS)
            qty = random.randint(1, 20)
            unit_price = UNIT_PRICES[product]
            total = (unit_price * qty).quantize(Decimal("0.01"))
            rows.append(
                Sale(
                    product=product,
                    category=category,
                    region=random.choice(REGIONS),
                    date=random_date(start, today),
                    quantity=qty,
                    unit_price=unit_price,
                    total=total,
                )
            )

        # ------------------------------------------------------------------ #
        # DATA TRAPS — intentional anomalies for the candidate to discover    #
        # ------------------------------------------------------------------ #

        # Trap 1: total does NOT equal quantity × unit_price (corrupt rows).
        # A candidate implementing the summary must decide whether to Sum('total')
        # or recompute with Sum(F('quantity') * F('unit_price')) — they differ here.
        rows.append(Sale(
            product="Laptop", category="Electronics", region="North",
            date=random_date(start, today), quantity=3,
            unit_price=Decimal("999.99"),
            total=Decimal("999.99"),   # wrong: should be 2999.97
        ))
        rows.append(Sale(
            product="Smartphone", category="Electronics", region="East",
            date=random_date(start, today), quantity=5,
            unit_price=Decimal("699.99"),
            total=Decimal("0.01"),     # wrong: should be 3499.95
        ))

        # Trap 2: a sale dated in the future.
        # A good candidate questions it or adds a date__lte=today guard.
        rows.append(Sale(
            product="Headphones", category="Electronics", region="West",
            date=today + timedelta(days=180),
            quantity=2, unit_price=Decimal("149.99"),
            total=Decimal("299.98"),
        ))

        # Trap 3: quantity = 0 → zero-revenue row.
        # Does the chart handle a zero bar? Does the candidate filter it out?
        rows.append(Sale(
            product="Yoga Mat", category="Sports", region="South",
            date=random_date(start, today),
            quantity=0, unit_price=Decimal("34.99"),
            total=Decimal("0.00"),
        ))

        # Trap 4: category casing inconsistency.
        # The existing filter uses __iexact so it still matches, but a candidate
        # who writes a naive equality check will get wrong counts.
        rows.append(Sale(
            product="Blender", category="home",   # lowercase — not canonical
            region="North", date=random_date(start, today),
            quantity=1, unit_price=Decimal("59.99"), total=Decimal("59.99"),
        ))
        rows.append(Sale(
            product="T-Shirt", category="CLOTHING",  # uppercase — not canonical
            region="South", date=random_date(start, today),
            quantity=4, unit_price=Decimal("19.99"), total=Decimal("79.96"),
        ))

        Sale.objects.bulk_create(rows)
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(rows)} sales rows (includes data traps)."))

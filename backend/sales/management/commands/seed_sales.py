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

        Sale.objects.bulk_create(rows)
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(rows)} sales rows."))

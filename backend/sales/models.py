from django.db import models


class Sale(models.Model):
    product = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    region = models.CharField(max_length=50)
    date = models.DateField()
    quantity = models.IntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.product} ({self.date})"

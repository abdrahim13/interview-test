from rest_framework import serializers

from .models import Sale


class SaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sale
        fields = [
            'id', 'product', 'category', 'region',
            'date', 'quantity', 'unit_price', 'total',
        ]

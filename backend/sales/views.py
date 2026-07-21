from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Sale
from .serializers import SaleSerializer


class SaleListView(generics.ListAPIView):
    """
    GET /api/sales/
    Returns a paginated list of sales.
    Supports filtering by ?category= and ?region= query params.
    """
    serializer_class = SaleSerializer

    def get_queryset(self):
        qs = Sale.objects.all()
        category = self.request.query_params.get('category')
        region = self.request.query_params.get('region')
        if category:
            qs = qs.filter(category__iexact=category)
        if region:
            qs = qs.filter(region__iexact=region)

        # TODO (candidate): support ?search= to filter by product name
        # Hint: use Sale.objects.filter(product__icontains=search)
        search = self.request.query_params.get('search')
        if search:
            pass  # TODO (candidate): apply the filter here

        return qs


@api_view(['GET'])
def sales_summary(request):
    """
    GET /api/sales/summary/
    Returns aggregated sales totals grouped by category.

    Expected response shape:
    [
        {"category": "Electronics", "total_revenue": 12345.67, "total_quantity": 340},
        {"category": "Clothing",    "total_revenue": 8765.00,  "total_quantity": 210},
        ...
    ]
    """
    # TODO (candidate): implement aggregation using Django ORM
    # Hint: use Sale.objects.values('category').annotate(...)
    return Response([])


from django.db.models import F
from rest_framework.views import APIView
from rest_framework.response import Response
from inventory.models import Product

class LowStockReportView(APIView):
    def get(self, request):
        products = Product.objects.filter(quantity__lte=F("reorder_level"))
        data = [
            {
                "id": p.id,
                "name": p.name,
                "sku": p.sku,
                "quantity": p.quantity,
                "reorder_level": p.reorder_level,
            }
            for p in products
        ]
        return Response(data)
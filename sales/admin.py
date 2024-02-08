from django.contrib import admin
from .models import StockMovement, Sale, SaleItem

admin.site.register(StockMovement)
admin.site.register(Sale)
admin.site.register(SaleItem)
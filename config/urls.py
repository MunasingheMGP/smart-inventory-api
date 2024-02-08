from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from inventory.views import CategoryViewSet, SupplierViewSet, ProductViewSet
from sales.views import StockMovementViewSet, SaleViewSet

router = DefaultRouter()
router.register(r"categories", CategoryViewSet)
router.register(r"suppliers", SupplierViewSet)
router.register(r"products", ProductViewSet)
router.register(r"stock-movements", StockMovementViewSet)
router.register(r"sales", SaleViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/reports/", include("reports.urls")),
]
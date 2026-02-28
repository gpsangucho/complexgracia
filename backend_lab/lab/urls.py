from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import LabTestViewSet, LabOrderViewSet

from .test_catalog_views import test_catalog_list_create, test_catalog_detail
from .lab_order_events_views import lab_order_events_list_create, lab_order_events_detail


router = DefaultRouter()
router.register(r"tests", LabTestViewSet, basename="tests")
router.register(r"orders", LabOrderViewSet, basename="orders")

urlpatterns = [
    # Mongo
    path("test_catalog/", test_catalog_list_create),
    path("test_calatog//", test_catalog_detail),
    path("lab_order_events/", lab_order_events_list_create),
    path("lab_order_events/", lab_order_events_detail),
]

urlpatterns += router.urls
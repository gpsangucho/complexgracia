from django.shortcuts import render

# Create your views here.


from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import LabOrder, LabTest
from .serializers import LabTestSerializer, LabOrderSerializer
from .permissions import IsAdminOrReadOnly

class LabTestViewSet(viewsets.ModelViewSet):
    queryset = LabTest.objects.all().order_by("id")
    serializer_class = LabTestSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["test_name"]
    ordering_fields = ["id", "test_name"]

class LabOrderViewSet(viewsets.ModelViewSet):
    queryset = LabOrder.objects.select_related("LabTest").all().order_by("-id")
    serializer_class = LabOrderSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["test_id"]
    search_fields = ["patient_name", "status", "test_id__nombre"]
    ordering_fields = ["id", "patient_name", "status", "created_at"]


    def get_permissions(self):
        # Público: SOLO listar vehículos
        if self.action == "list":
            return [AllowAny()]
        return super().get_permissions()
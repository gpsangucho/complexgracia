from rest_framework import serializers
from .models import LabTest, LabOrder

class LabTestSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTest
        fields = ["id", "test_name"]

class LabOrderSerializer(serializers.ModelSerializer):
    nombre_test = serializers.CharField(source="test_id.test_name", read_only=True)

    class Meta:
        model = LabOrder
        fields = ["id", "test_id", "nombre_test", "patient_name", "status", "result_summary", "created_at"]
        
    
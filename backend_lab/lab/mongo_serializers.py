from rest_framework import serializers

class TestCatalogSerializer(serializers.Serializer):
    test_name = serializers.CharField(max_length=120)
    category = serializers.CharField(max_length=120)
    normal_range = serializers.CharField(max_length=120)
    method = serializers.CharField(max_length=120)
    is_active = serializers.BooleanField(default=True)

class LabOrderEventsSerializer(serializers.Serializer):
    
    class Estado:
        CREATED = "creado"
        PROCESSING = "en_proceso"
        COMPLETED = "completado"
        CANCELLED = "cancelado"
        
        CHOICES = [
            (CREATED, "Creado"),
            (PROCESSING, "En proceso"),
            (COMPLETED, "Completado"),
            (CANCELLED,"Cancelado"),
        ]
        
    class Sources:
        WEB = "web"
        MOVIL = "movil"
        SYSTEM = "system"
               
        CHOICES = [
            (WEB, "Web"),
            (MOVIL, "Movil"),
            (SYSTEM, "System"),
        ]

    
    lab_order_id = serializers.IntegerField()
    event_type = serializers.ChoiceField(choices=Estado.CHOICES,default=Estado.PROCESSING)
    source = serializers.ChoiceField(choices=Sources.CHOICES,default=Sources.WEB)
    note = serializers.CharField()
    created_at = serializers.DateTimeField()
from rest_framework import serializers
from .models import TipoTaller, Taller

class TipoTallerSerializer(serializers.ModelSerializer):
    talleres_count = serializers.SerializerMethodField()
    
    class Meta:
        model = TipoTaller
        fields = ['id', 'nombre', 'descripcion', 'imagen', 'activo', 'talleres_count', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']
    
    def get_talleres_count(self, obj):
        return obj.talleres.count()

class TallerSerializer(serializers.ModelSerializer):
    tipo_taller_nombre = serializers.CharField(source='tipo_taller.nombre', read_only=True)
    
    class Meta:
        model = Taller
        fields = ['id', 'tipo_taller', 'tipo_taller_nombre', 'tema', 'fecha', 'duracion', 'ponente', 'imagen', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class TallerDetailSerializer(serializers.ModelSerializer):
    tipo_taller_data = TipoTallerSerializer(source='tipo_taller', read_only=True)
    
    class Meta:
        model = Taller
        fields = ['id', 'tipo_taller', 'tipo_taller_data', 'tema', 'fecha', 'duracion', 'ponente', 'imagen', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

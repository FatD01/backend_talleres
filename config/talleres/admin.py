from django.contrib import admin
from .models import TipoTaller, Taller

@admin.register(TipoTaller)
class TipoTallerAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'activo', 'created_at']
    list_filter = ['activo']
    search_fields = ['nombre', 'descripcion']

@admin.register(Taller)
class TallerAdmin(admin.ModelAdmin):
    list_display = ['tema', 'tipo_taller', 'ponente', 'fecha', 'duracion']
    list_filter = ['tipo_taller', 'fecha']
    search_fields = ['tema', 'ponente']
    date_hierarchy = 'fecha'

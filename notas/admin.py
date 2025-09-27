from django.contrib import admin
from .models import Nota

@admin.register(Nota)
class NotaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'autor', 'fecha_creacion', 'fecha_modificacion']
    list_filter = ['fecha_creacion', 'fecha_modificacion', 'autor']
    search_fields = ['titulo', 'contenido']
    readonly_fields = ['fecha_creacion', 'fecha_modificacion']

from django.contrib import admin

# Register your models here.
from .models import MensajeContacto

# Register your models here.
@admin.register(MensajeContacto)

class MensajeContactoAdmin(admin.ModelAdmin):
    list_display=("nombre","email","asunto","fecha_envio","mensaje")
    search_fields=("nombre","email","asunto","mensaje")
    list_filter=("fecha_envio",)
    readonly_fields=("nombre","email","asunto","mensaje","fecha_envio")

    fieldsets=(
        ('Datos del remitente',{'fields':('nombre','email')}),
        ('Mensaje',{'fields':('fecha_envio',),'classes':('collapse')})
    )
    def has_add_permission(self, request):
        return False

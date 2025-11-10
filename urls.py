# contacto/urls.py (Corregido)

from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

app_name="contacto"
urlpatterns=[
    # 🛑 CAMBIO CLAVE: Usamos 'views.contacto' para que coincida con la función en views.py
    path('', views.contacto, name="formulario") 
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
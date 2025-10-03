from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("administracion.urls")),
    path('productos/', include('productos.urls')),
    path("pedidos/", include("pedidos.urls")),
    path("clientes/", include("clientes.urls")),
]
from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("registro/", views.registro_view, name="registro"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("", views.dashboard, name="home"),  # Redirige al dashboard

    # Dashboards por rol
    path("dashboard/admin/", views.admin_dashboard, name="admin_dashboard"),
    path("dashboard/empleado/", views.empleado_dashboard, name="empleado_dashboard"),
    path("dashboard/cliente/", views.cliente_dashboard, name="cliente_dashboard"),

    # Nueva vista para que el admin gestione usuarios
    path("dashboard/admin/usuarios/", views.gestionar_usuarios, name="gestionar_usuarios"),
]

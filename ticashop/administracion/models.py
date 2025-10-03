from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    ROLES = (
        ("admin", "Administrador"),
        ("empleado", "Empleado"),
        ("cliente", "Cliente"),
    )
    rol = models.CharField(max_length=20, choices=ROLES, default="cliente")
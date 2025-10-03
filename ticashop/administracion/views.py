from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegistroForm
from .models import Usuario
from .forms import CambiarRolForm

# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Usuario o contraseña inválidos")
    return render(request, "login.html")


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect("login")

# REGISTRO (versión simple, sin validaciones avanzadas)
def registro_view(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.save()
            login(request, user)
            return redirect("cliente_dashboard")  # o dashboard según rol
    else:
        form = RegistroForm()
    return render(request, "registro.html", {"form": form})

# DASHBOARD GENERAL (redirige según rol)
def dashboard(request):
    if not request.user.is_authenticated:
        return redirect("login")
    
    rol = (request.user.rol or "").lower()  # normaliza a minúscula
    
    if rol == "admin":
        return redirect("admin_dashboard")
    elif rol == "empleado":
        return redirect("empleado_dashboard")
    else:
        return redirect("cliente_dashboard")

# DASHBOARD ADMIN
def admin_dashboard(request):
    if not request.user.is_authenticated or request.user.rol != "admin":
        return redirect("login")
    return render(request, "admin_dashboard.html")


# DASHBOARD EMPLEADO
def empleado_dashboard(request):
    if not request.user.is_authenticated or request.user.rol != "empleado":
        return redirect("login")
    return render(request, "empleado_dashboard.html")


# DASHBOARD CLIENTE
def cliente_dashboard(request):
    if not request.user.is_authenticated or request.user.rol != "cliente":
        return redirect("login")
    return render(request, "cliente_dashboard.html")





def gestionar_usuarios(request):
    if not request.user.is_authenticated or request.user.rol != "admin":
        return redirect("login")

    usuarios = Usuario.objects.all()

    if request.method == "POST":
        user_id = request.POST.get("user_id")
        user = Usuario.objects.get(id=user_id)
        form = CambiarRolForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, f"Rol de {user.username} actualizado")
            return redirect("gestionar_usuarios")
    else:
        forms = [(u, CambiarRolForm(instance=u)) for u in usuarios]  # 👈 Lista de tuplas

    return render(request, "gestionar_usuarios.html", {"forms": forms})

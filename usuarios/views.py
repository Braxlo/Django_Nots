from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import FormularioRegistro, FormularioLogin

def login_view(request):
    if request.user.is_authenticated:
        return redirect('notas:lista_notas')
    
    if request.method == 'POST':
        form = FormularioLogin(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'¡Bienvenido, {user.first_name or user.username}!')
            return redirect('notas:lista_notas')
        else:
            # Mostrar errores específicos
            if 'username' in form.errors:
                messages.error(request, 'Usuario o contraseña incorrectos.')
            elif 'password' in form.errors:
                messages.error(request, 'Usuario o contraseña incorrectos.')
            else:
                messages.error(request, 'Error en el formulario. Verifica tus datos.')
    else:
        form = FormularioLogin()
    
    return render(request, 'usuarios/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'Has cerrado sesión exitosamente.')
    return redirect('usuarios:login')

class RegistroView(CreateView):
    form_class = FormularioRegistro
    template_name = 'usuarios/registro.html'
    success_url = reverse_lazy('usuarios:login')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, '¡Registro exitoso! Ahora puedes iniciar sesión.')
        return response

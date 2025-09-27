from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Nota
from .forms import FormularioNota

class ListaNotasView(LoginRequiredMixin, ListView):
    model = Nota
    template_name = 'notas/lista_notas.html'
    context_object_name = 'notas'
    paginate_by = 10
    
    def get_queryset(self):
        # Solo mostrar las notas del usuario autenticado
        return Nota.objects.filter(autor=self.request.user)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_notas'] = self.get_queryset().count()
        return context

class CrearNotaView(LoginRequiredMixin, CreateView):
    model = Nota
    form_class = FormularioNota
    template_name = 'notas/crear_nota.html'
    success_url = reverse_lazy('notas:lista_notas')
    
    def form_valid(self, form):
        form.instance.autor = self.request.user
        messages.success(self.request, 'Nota creada exitosamente.')
        return super().form_valid(form)

class EditarNotaView(LoginRequiredMixin, UpdateView):
    model = Nota
    form_class = FormularioNota
    template_name = 'notas/editar_nota.html'
    success_url = reverse_lazy('notas:lista_notas')
    
    def get_queryset(self):
        # Solo permitir editar notas del usuario autenticado
        return Nota.objects.filter(autor=self.request.user)
    
    def form_valid(self, form):
        messages.success(self.request, 'Nota actualizada exitosamente.')
        return super().form_valid(form)

class EliminarNotaView(LoginRequiredMixin, DeleteView):
    model = Nota
    template_name = 'notas/eliminar_nota.html'
    success_url = reverse_lazy('notas:lista_notas')
    
    def get_queryset(self):
        # Solo permitir eliminar notas del usuario autenticado
        return Nota.objects.filter(autor=self.request.user)
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Nota eliminada exitosamente.')
        return super().delete(request, *args, **kwargs)

@login_required
def detalle_nota(request, pk):
    nota = get_object_or_404(Nota, pk=pk, autor=request.user)
    return render(request, 'notas/detalle_nota.html', {'nota': nota})

@login_required
def buscar_notas(request):
    query = request.GET.get('q')
    notas = Nota.objects.filter(autor=request.user)
    
    if query:
        notas = notas.filter(
            Q(titulo__icontains=query) | Q(contenido__icontains=query)
        )
    
    context = {
        'notas': notas,
        'query': query,
        'total_resultados': notas.count()
    }
    
    return render(request, 'notas/buscar_notas.html', context)

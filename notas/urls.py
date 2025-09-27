from django.urls import path
from . import views

app_name = 'notas'

urlpatterns = [
    path('', views.ListaNotasView.as_view(), name='lista_notas'),
    path('crear/', views.CrearNotaView.as_view(), name='crear_nota'),
    path('<int:pk>/', views.detalle_nota, name='detalle_nota'),
    path('<int:pk>/editar/', views.EditarNotaView.as_view(), name='editar_nota'),
    path('<int:pk>/eliminar/', views.EliminarNotaView.as_view(), name='eliminar_nota'),
    path('buscar/', views.buscar_notas, name='buscar_notas'),
]

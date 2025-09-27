from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Nota(models.Model):
    titulo = models.CharField(max_length=200, verbose_name='Título')
    contenido = models.TextField(verbose_name='Contenido')
    autor = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Autor')
    fecha_creacion = models.DateTimeField(default=timezone.now, verbose_name='Fecha de creación')
    fecha_modificacion = models.DateTimeField(auto_now=True, verbose_name='Fecha de modificación')
    
    class Meta:
        verbose_name = 'Nota'
        verbose_name_plural = 'Notas'
        ordering = ['-fecha_modificacion']
    
    def __str__(self):
        return self.titulo

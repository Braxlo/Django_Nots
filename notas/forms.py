from django import forms
from .models import Nota

class FormularioNota(forms.ModelForm):
    class Meta:
        model = Nota
        fields = ['titulo', 'contenido']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Título de la nota'
            }),
            'contenido': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Escribe el contenido de tu nota aquí...'
            })
        }
        labels = {
            'titulo': 'Título',
            'contenido': 'Contenido'
        }

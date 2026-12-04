from django import forms
from .models import Pelicula, Serie


class PeliculaForm(forms.ModelForm):
    class Meta:
        model = Pelicula
        fields = ['titulo', 'descripcion', 'fecha_estreno', 'director', 'calificacion']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el título de la película'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Ingrese una descripción o sinopsis'
            }),
            'fecha_estreno': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'director': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del director'
            }),
            'calificacion': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.1',
                'min': '0',
                'max': '10',
                'placeholder': 'Ejemplo: 8.5'
            }),
        }


class SerieForm(forms.ModelForm):
    class Meta:
        model = Serie
        fields = ['titulo', 'descripcion', 'fecha_estreno', 'temporadas', 'finalizada']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el título de la serie'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Ingrese una descripción o sinopsis'
            }),
            'fecha_estreno': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'temporadas': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'placeholder': 'Número de temporadas'
            }),
            'finalizada': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
from django import forms
from .models import Documento, RevisionDocumento

class DocumentoForm(forms.ModelForm):
    class Meta:
        model = Documento
        fields = ['titulo', 'tipo', 'codigo', 'version', 'archivo', 'fecha_publicacion', 'autor', 'revisor', 'palabras_clave', 'estado', 'resumen', 'fecha_proxima_revision']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'codigo': forms.TextInput(attrs={'class': 'form-control'}),
            'version': forms.TextInput(attrs={'class': 'form-control'}),
            'archivo': forms.FileInput(attrs={'class': 'form-control'}),
            'fecha_publicacion': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'autor': forms.TextInput(attrs={'class': 'form-control'}),
            'revisor': forms.TextInput(attrs={'class': 'form-control'}),
            'palabras_clave': forms.TextInput(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'resumen': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'fecha_proxima_revision': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

class RevisionDocumentoForm(forms.ModelForm):
    class Meta:
        model = RevisionDocumento
        fields = ['version', 'fecha', 'autor', 'cambios', 'archivo']
        widgets = {
            'version': forms.TextInput(attrs={'class': 'form-control'}),
            'fecha': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'autor': forms.TextInput(attrs={'class': 'form-control'}),
            'cambios': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'archivo': forms.FileInput(attrs={'class': 'form-control'}),
        }
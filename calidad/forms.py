from django import forms
from .models import Equipo, Calibracion, Mantenimiento

class EquipoForm(forms.ModelForm):
    class Meta:
        model = Equipo
        fields = ['nombre', 'codigo_interno', 'tipo', 'numero_serie', 'fecha_compra', 'ubicacion', 'estado', 'observaciones']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'codigo_interno': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'numero_serie': forms.TextInput(attrs={'class': 'form-control'}),
            'fecha_compra': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'ubicacion': forms.TextInput(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class CalibracionForm(forms.ModelForm):
    class Meta:
        model = Calibracion
        fields = ['equipo', 'tipo', 'fecha', 'proxima_fecha', 'tecnico', 'resultados', 'certificado', 'observaciones']
        widgets = {
            'equipo': forms.Select(attrs={'class': 'form-select'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'fecha': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'proxima_fecha': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'tecnico': forms.TextInput(attrs={'class': 'form-control'}),
            'resultados': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'certificado': forms.FileInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class MantenimientoForm(forms.ModelForm):
    class Meta:
        model = Mantenimiento
        fields = ['equipo', 'tipo', 'tecnico', 'descripcion', 'resultados', 'costo', 'proximo_mantenimiento']
        widgets = {
            'equipo': forms.Select(attrs={'class': 'form-select'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'tecnico': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'resultados': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'costo': forms.NumberInput(attrs={'class': 'form-control'}),
            'proximo_mantenimiento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
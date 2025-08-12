from django import forms
from .models import Muestra, AnalisisSolicitado
from tecnicas.models import TecnicaAnalitica

class MuestraForm(forms.ModelForm):
    class Meta:
        model = Muestra
        fields = ['cliente', 'tipo', 'descripcion', 'fecha_estimada_entrega', 'responsable_tecnico', 'estado', 'observaciones']
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-select'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'fecha_estimada_entrega': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'responsable_tecnico': forms.Select(attrs={'class': 'form-select'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class AnalisisSolicitadoForm(forms.ModelForm):
    class Meta:
        model = AnalisisSolicitado
        fields = ['tecnica']
        widgets = {
            'tecnica': forms.Select(attrs={'class': 'form-select'}),
        }

AnalisisSolicitadoFormSet = forms.inlineformset_factory(
    Muestra, 
    AnalisisSolicitado, 
    form=AnalisisSolicitadoForm,
    extra=1,
    can_delete=True
)
from django import forms
from .models import Proyecto

class ProyectoForm(forms.ModelForm):
    """
    Formulario basado en el modelo Proyecto.
    Permite crear y editar proyectos fácilmente.
    """
    class Meta:
        model = Proyecto
        fields = ['nombre', 'descripcion', 'presupuesto', 'estado']
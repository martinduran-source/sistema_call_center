from django import forms
from .models import Empleado, Departamento, Puesto, Turno, Campana, Asignacion

class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = '__all__'

class DepartamentoForm(forms.ModelForm):
    class Meta:
        model = Departamento
        fields = '__all__'

class PuestoForm(forms.ModelForm):
    class Meta:
        model = Puesto
        fields = '__all__'

class TurnoForm(forms.ModelForm):
    class Meta:
        model = Turno
        fields = '__all__'

class CampanaForm(forms.ModelForm):
    class Meta:
        model = Campana
        fields = '__all__'


class AsignacionForm(forms.ModelForm):
    class Meta:
        model = Asignacion
        fields = '__all__'
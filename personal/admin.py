from django.contrib import admin

# Register your models here.
from .models import Departamento, Puesto, Turno, Campana, Empleado, Asignacion

admin.site.register(Departamento)
admin.site.register(Puesto)
admin.site.register(Turno)
admin.site.register(Campana)
admin.site.register(Empleado)
admin.site.register(Asignacion)
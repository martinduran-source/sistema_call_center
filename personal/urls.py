from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('gestion/', views.gestion, name='gestion'),

    path('empleados/', views.lista_empleados, name='lista_empleados'),
    path('empleados/crear/', views.crear_empleado, name='crear_empleado'),
    path('empleados/editar/<int:empleado_id>/', views.editar_empleado, name='editar_empleado'),
    path('empleados/eliminar/<int:empleado_id>/', views.eliminar_empleado, name='eliminar_empleado'),
    path('departamentos/crear/',views.crear_departamento, name='crear_departamento'),
    path('puestos/crear/', views.crear_puesto,name='crear_puesto'),
    path('turnos/crear/', views.crear_turno,name='crear_turno'),
    path('campanas/crear/',views.crear_campana,name='crear_campana'),
    path('asignaciones/crear/',views.crear_asignacion,name='crear_asignacion'),
    path('empleados/editar/<int:empleado_id>/', views.editar_empleado, name='editar_empleado'),
    path('empleados/eliminar/<int:empleado_id>/', views.eliminar_empleado, name='eliminar_empleado'),

]
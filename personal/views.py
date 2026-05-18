
from django.shortcuts import render, redirect, get_object_or_404

from .models import (Empleado,Departamento,Puesto,Turno,Campana,Asignacion)

from .forms import (EmpleadoForm,DepartamentoForm,PuestoForm,TurnoForm,CampanaForm,AsignacionForm)
# Create your views here.


def inicio(request):
    return render(request, 'personal/inicio.html', {
        'empleados': Empleado.objects.count(),
        'departamentos': Departamento.objects.count(),
        'puestos': Puesto.objects.count(),
        'turnos': Turno.objects.count(),
        'campanas': Campana.objects.count(),
        'asignaciones': Asignacion.objects.count(),
    })


def lista_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'personal/empleados/lista.html', {'empleados': empleados})


def crear_empleado(request):
    form = EmpleadoForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('lista_empleados')

    return render(request, 'personal/formulario.html', {
        'form': form,
        'titulo': 'Registrar empleado'
    })


def editar_empleado(request, empleado_id):
    empleado = get_object_or_404(Empleado, id=empleado_id)
    form = EmpleadoForm(request.POST or None, instance=empleado)

    if form.is_valid():
        form.save()
        return redirect('lista_empleados')

    return render(request, 'personal/formulario.html', {
        'form': form,
        'titulo': 'Editar empleado'
    })


def eliminar_empleado(request, empleado_id):
    empleado = get_object_or_404(Empleado, pk=empleado_id)
    if empleado:
        empleado.delete()
        return redirect('lista_empleados')

def crear_departamento(request):
    form = DepartamentoForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('gestion')

    return render(request, 'personal/formulario.html', {
        'form': form,
        'titulo': 'Registrar departamento'
    })


def crear_puesto(request):
    form = PuestoForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('gestion')

    return render(request, 'personal/formulario.html', {
        'form': form,
        'titulo': 'Registrar puesto'
    })


def crear_turno(request):
    form = TurnoForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('gestion')

    return render(request, 'personal/formulario.html', {
        'form': form,
        'titulo': 'Registrar turno'
    })


def crear_campana(request):
    form = CampanaForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('gestion')

    return render(request, 'personal/formulario.html', {
        'form': form,
        'titulo': 'Registrar campaña'
    })


def crear_asignacion(request):
    form = AsignacionForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('gestion')

    return render(request, 'personal/formulario.html', {
        'form': form,
        'titulo': 'Registrar asignación'
    })

def gestion(request):
    empleados = Empleado.objects.all()
    departamentos = Departamento.objects.all()
    puestos = Puesto.objects.all()
    turnos = Turno.objects.all()
    campanas = Campana.objects.all()
    asignaciones = Asignacion.objects.all()

    contexto = {
        'empleados': empleados,
        'departamentos': departamentos,
        'puestos': puestos,
        'turnos': turnos,
        'campanas': campanas,
        'asignaciones': asignaciones,
    }

    return render(request, 'personal/gestion.html', contexto)
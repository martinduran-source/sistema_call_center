from django.db import models
# Create your models here.

class Departamento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return f"{self.nombre} {self.descripcion}"

class Puesto(models.Model):
    nombre = models.CharField(max_length=100)
    salario_base = models.DecimalField(max_digits=10, decimal_places=2)
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} {self.salario_base} {self.departamento}"


class Turno(models.Model):
    nombre = models.CharField(max_length=50)
    hora_entrada = models.TimeField()
    hora_salida = models.TimeField()

    def __str__(self):
        return f"{self.nombre} {self.hora_entrada} {self.hora_salida}"


class Campana(models.Model):
    nombre = models.CharField(max_length=100)
    cliente = models.CharField(max_length=100)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.nombre} {self.cliente} {self.fecha_inicio} {self.fecha_fin}"


class Empleado(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
    fecha_contratacion = models.DateField()
    puesto = models.ForeignKey(Puesto, on_delete=models.CASCADE)
    turno = models.ForeignKey(Turno, on_delete=models.CASCADE)
    campana = models.ForeignKey(Campana, on_delete=models.CASCADE)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido} {self.correo} {self.telefono}{self.fecha_contratacion} {self.puesto} {self.turno} {self.activo}"


class Asignacion(models.Model):
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE)
    campana = models.ForeignKey(Campana, on_delete=models.CASCADE)
    fecha_asignacion = models.DateField(auto_now_add=True)
    rol = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.empleado}  {self.campana}{self.fecha_asignacion}  {self.rol}"
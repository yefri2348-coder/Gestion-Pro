from django.db import models

class Proyecto(models.Model):
    """
    Modelo que representa un proyecto dentro del sistema Gestión Pro.
    Django creará automáticamente el campo id como llave primaria autoincremental.
    """

    nombre = models.CharField(max_length=100)  # Nombre del proyecto
    descripcion = models.TextField()  # Descripción detallada
    presupuesto = models.DecimalField(max_digits=10, decimal_places=2)  # Presupuesto asignado
    estado = models.CharField(max_length=50)  # Estado del proyecto (En proceso, Finalizado, etc.)
    fecha_creacion = models.DateField(auto_now_add=True)  # Se asigna automáticamente al crear
    fecha_actualizacion = models.DateField(auto_now=True)  # Se actualiza al modificar

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'proyectos'  # Nombre exacto de la tabla en MySQL
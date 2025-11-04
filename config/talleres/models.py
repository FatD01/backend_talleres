from django.db import models

# Create your models here.
class TipoTaller(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='tipos_talleres/', blank=True, null=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tipo_taller'
        verbose_name = 'Tipo de Taller'
        verbose_name_plural = 'Tipos de Talleres'

    def __str__(self):
        return self.nombre
    

class Taller(models.Model):
    tipo_taller= models.ForeignKey(TipoTaller, on_delete=models.CASCADE, related_name='talleres')
    tema= models.CharField(max_length=200)
    fecha = models.DateField()
    duracion = models.IntegerField(help_text='Duración en minutos')
    ponente = models.CharField(max_length=150)
    imagen = models.ImageField(upload_to='talleres/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'taller'
        verbose_name = 'Taller'
        verbose_name_plural = 'Talleres'
        ordering = ['-fecha']

    def __str__(self):
        return f"{self.tema} - {self.ponente}"



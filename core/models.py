from django.db import models
from django.contrib.auth.models import User

class Modulo(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre

class Diagnostico(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    modulo = models.ForeignKey(Modulo, on_delete=models.CASCADE)
    puntuacion = models.IntegerField()

class Progreso(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    modulo = models.ForeignKey(Modulo, on_delete=models.CASCADE)
    completado = models.BooleanField(default=False)

class Certificado(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    fecha_emision = models.DateTimeField(auto_now_add=True)
    archivo = models.FileField(upload_to='certificados/')

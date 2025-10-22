from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    dni = models.IntegerField(unique=True)

    def __str__(self):
        return f"{self.nombre} — {self.email} — DNI {self.dni}"
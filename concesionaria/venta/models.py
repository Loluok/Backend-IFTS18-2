from django.db import models
from cliente.models import Cliente
from vehiculo.models import Vehiculo

# Create your models here.
class Venta(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='ventas')
    vehiculo = models.OneToOneField(Vehiculo, on_delete=models.CASCADE, related_name='venta')
    fecha_venta = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'Venta de {self.vehiculo} a {self.cliente} el {self.fecha_venta}'

    @property
    def precio(self):
        return self.vehiculo.precio
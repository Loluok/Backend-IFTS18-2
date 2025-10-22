from django.shortcuts import render
from .models import Venta
# Create your views here.

def venta_lista(request):
    ventas = Venta.objects.all().order_by("-fecha_venta")
    ventas = Venta.objects.all().order_by("-vehiculo__precio") # __ para acceder a campos de modelos relacionados por fk o onetoone
    return render(
        request,
        "venta/lista.html",
        {"ventas": ventas},
    )   
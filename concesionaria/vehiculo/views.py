from django.shortcuts import render
from .models import Vehiculo 

# Create your views here.

def vehiculo_lista(request):
    autos = Vehiculo.objects.all().order_by("marca", "modelo") 
    return render(                                            
        request,
        "vehiculo/lista.html",                               
        {"vehiculos": autos},                                 
    )


# ésto genera una consulta a la bdd
# pido que me lo ordene por marca y modelo, y me genera un responsive
# el template sería vehiculo/lista.html
# le paso el contexto con la variable vehiculos que contiene todos los autos
from django.shortcuts import render
from .models import Cliente
# Create your views here.

def cliente_lista(request):
    clientes = Cliente.objects.all().order_by("nombre")
    return render(
        request,
        "cliente/lista.html",
        {"clientes": clientes},
    )

# le consulto a la bdd todos los clientes 
# los ordeno por nombre 
# le paso al template cliente/lista.html el contexto con la variable cliente
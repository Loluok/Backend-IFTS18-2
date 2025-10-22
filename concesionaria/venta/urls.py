from django.urls import path, include
from .views import venta_lista 

urlpatterns = [
    path('', venta_lista, name='venta_lista'),
]
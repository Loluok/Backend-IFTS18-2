from django.urls import path
from . import views 

urlpatterns = [
    path("", views.vehiculo_lista, name="vehiculo_lista"),
]
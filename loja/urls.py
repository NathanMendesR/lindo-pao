

from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("salvar-pedido/", views.salvar_pedido, name="salvar_pedido"),
]


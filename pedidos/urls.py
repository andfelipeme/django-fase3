from django.urls import path

from . import views

app_name = "pedidos"
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("nuevo/", views.nuevo_pedido, name="nuevo_pedido"),
]

from django.urls import path

from . import views

app_name = "pedidos"
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("nuevo/", views.nuevo_pedido, name="nuevo_pedido"),
    path("pedidos/<pk>/editar", views.editar_pedido, name="editar_pedido"),
    path("pedidos/<pk>/borrar", views.borrar_pedido, name="borrar_pedido"),
]

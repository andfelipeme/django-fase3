from django.urls import path

from . import views

app_name = "pedidos"
urlpatterns = [
    path("", views.PedidoListView.as_view(), name="inicio"),
    path("nuevo/", views.PedidoCreateView.as_view(), name="nuevo_pedido"),
    path("<int:pk>/editar/", views.PedidoUpdateView.as_view(), name="editar_pedido"),
    path("<int:pk>/borrar/", views.PedidoDeleteView.as_view(), name="borrar_pedido"),
]

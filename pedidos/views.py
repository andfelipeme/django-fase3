from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import PedidoForm
from .models import Pedido


class PedidoListView(ListView):
    model = Pedido
    ordering = ["-fecha"]
    template_name = "pedidos/inicio.html"
    context_object_name = "pedidos"
    extra_context = {"titulo": "Pedidos del taller"}


class PedidoCreateView(SuccessMessageMixin, CreateView):
    model = Pedido
    form_class = PedidoForm
    success_url = reverse_lazy("pedidos:inicio")
    extra_context = {"titulo": "Nuevo pedido"}
    success_message = "Pedido %(cliente)s - %(pieza)s creado."


class PedidoUpdateView(SuccessMessageMixin, UpdateView):
    model = Pedido
    form_class = PedidoForm
    success_url = reverse_lazy("pedidos:inicio")
    extra_context = {"titulo": "Editar pedido"}
    success_message = "Pedido %(cliente)s - %(pieza)s actualizado."


class PedidoDeleteView(DeleteView):
    model = Pedido
    template_name = "pedidos/pedido_confirmar_borrar.html"
    success_url = reverse_lazy("pedidos:inicio")
    extra_context = {"titulo": "Borrar pedido"}

    def form_valid(self, form):
        respuesta = super().form_valid(form)
        messages.success(self.request, f"Pedido {self.object} borrado.")
        return respuesta

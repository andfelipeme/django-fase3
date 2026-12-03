from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from .forms import PedidoForm
from .models import Pedido


class PedidoListView(ListView):
    model = Pedido
    ordering = ["-fecha"]
    template_name = "pedidos/inicio.html"
    context_object_name = "pedidos"
    extra_context = {"titulo": "Pedidos del taller"}


class PedidoCreateView(CreateView):
    model = Pedido
    form_class = PedidoForm
    success_url = reverse_lazy("pedidos:inicio")
    extra_context = {"titulo": "Nuevo pedido"}


class PedidoUpdateView(UpdateView):
    model = Pedido
    form_class = PedidoForm
    success_url = reverse_lazy("pedidos:inicio")
    extra_context = {"titulo": "Editar pedido"}


def borrar_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    if request.method == "POST":
        pedido.delete()
        messages.success(request, f"Pedido {pedido} borrado.")
        return redirect("pedidos:inicio")
    contexto = {"titulo": "Borrar pedido", "pedido": pedido}

    return render(request, "pedidos/pedido_confirmar_borrar.html", contexto)

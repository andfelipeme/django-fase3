from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import ListView

from .forms import PedidoForm
from .models import Pedido


class PedidoListView(ListView):
    model = Pedido
    ordering = ["-fecha"]
    template_name = "pedidos/inicio.html"
    context_object_name = "pedidos"
    extra_context = {"titulo": "Pedidos del taller"}


def nuevo_pedido(request):
    if request.method == "POST":
        form = PedidoForm(request.POST)
        if form.is_valid():
            pedido = form.save()
            messages.success(request, f"Pedido {pedido} creado.")
            return redirect("pedidos:inicio")
    else:
        form = PedidoForm()
    contexto = {"titulo": "Nuevo pedido", "form": form}

    return render(request, "pedidos/pedido_form.html", contexto)


def editar_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    if request.method == "POST":
        form = PedidoForm(request.POST, instance=pedido)
        if form.is_valid():
            pedido = form.save()
            messages.success(request, f"Pedido {pedido} actualizado.")
            return redirect("pedidos:inicio")
    else:
        form = PedidoForm(instance=pedido)
    contexto = {"titulo": f"Editar pedido: {pedido}", "form": form}

    return render(request, "pedidos/pedido_form.html", contexto)


def borrar_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    if request.method == "POST":
        pedido.delete()
        messages.success(request, f"Pedido {pedido} borrado.")
        return redirect("pedidos:inicio")
    contexto = {"titulo": "Borrar pedido", "pedido": pedido}

    return render(request, "pedidos/pedido_confirmar_borrar.html", contexto)

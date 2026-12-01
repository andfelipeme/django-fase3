from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PedidoForm
from .models import Pedido


def inicio(request):
    lista = Pedido.objects.order_by("-fecha")
    contexto = {"titulo": "Pedidos del taller", "pedidos": lista}

    return render(request, "pedidos/inicio.html", contexto)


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
            messages.success(request, f"Pedido {pedido} editado.")
            return redirect("pedidos:inicio")
    else:
        form = PedidoForm(instance=pedido)
    contexto = {"titulo": f"Editar pedido: {pedido}", "form": form}

    return render(request, "pedidos/pedido_form.html", contexto)


def borrar_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    if request.method == "POST":
        pedido = pedido.delete()
        messages.success(request, f"Pedido {pedido} borrado.")
        return redirect("pedidos:inicio")
    contexto = {"titulo": "Borrar pedido", "pedido": pedido}

    return render(request, "pedidos/pedido_confirmar_borrar.html", contexto)

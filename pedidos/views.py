from django.shortcuts import redirect, render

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
            form.save()
            return redirect("pedidos:inicio")
    else:
        form = PedidoForm()
    contexto = {"titulo": "Nuevo pedido", "form": form}
    return render(request, "pedidos/pedido_form.html", contexto)

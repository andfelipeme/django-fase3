from django.shortcuts import redirect, render

from .forms import MaterialForm
from .models import Material


def inicio(request):
    contexto = {"titulo": "Inventario de Taller VHAJ"}

    return render(request, "inventario/inicio.html", contexto)


def materiales(request):
    lista = Material.objects.order_by("nombre", "color")
    contexto = {"titulo": "Materiales del taller", "materiales": lista}

    return render(request, "inventario/materiales.html", contexto)


def nuevo_material(request):
    if request.method == "POST":
        form = MaterialForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inventario:materiales")
    else:
        form = MaterialForm()
    contexto = {"titulo": "Nuevo material", "form": form}

    return render(request, "inventario/material_form.html", contexto)

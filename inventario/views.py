from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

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
            material = form.save()
            messages.success(request, f"Material {material} creado.")
            return redirect("inventario:materiales")
    else:
        form = MaterialForm()
    contexto = {"titulo": "Nuevo material", "form": form}

    return render(request, "inventario/material_form.html", contexto)


def editar_material(request, pk):
    material = get_object_or_404(Material, pk=pk)
    if request.method == "POST":
        form = MaterialForm(request.POST, instance=material)
        if form.is_valid():
            material = form.save()
            messages.success(request, f"Material {material} actualizado.")
            return redirect("inventario:materiales")
    else:
        form = MaterialForm(instance=material)

    contexto = {"titulo": "Editar material", "form": form}

    return render(request, "inventario/material_form.html", contexto)


def borrar_material(request, pk):
    material = get_object_or_404(Material, pk=pk)
    en_uso = material.pedido_set.exists()
    if request.method == "POST" and not en_uso:
        material = material.delete()
        messages.success(request, f"Material {material} borrado.")
        return redirect("inventario:materiales")

    contexto = {"titulo": "Borrar material", "material": material, "en_uso": en_uso}

    return render(request, "inventario/material_confirmar_borrar.html", contexto)

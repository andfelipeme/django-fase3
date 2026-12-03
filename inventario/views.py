from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from .forms import MaterialForm
from .models import Material


def inicio(request):
    contexto = {"titulo": "Inventario de Taller VHAJ"}

    return render(request, "inventario/inicio.html", contexto)


class MaterialListView(ListView):
    model = Material
    ordering = ["nombre", "color"]
    template_name = "inventario/materiales.html"
    context_object_name = "materiales"
    extra_context = {"titulo": "Materiales del taller"}


class MaterialCreateView(CreateView):
    model = Material
    form_class = MaterialForm
    success_url = reverse_lazy("inventario:materiales")
    extra_context = {"titulo": "Nuevo material"}


class MaterialUpdateView(UpdateView):
    model = Material
    form_class = MaterialForm
    success_url = reverse_lazy("inventario:materiales")
    extra_context = {"titulo": "Editar material"}


def borrar_material(request, pk):
    material = get_object_or_404(Material, pk=pk)
    en_uso = material.pedido_set.exists()
    if request.method == "POST" and not en_uso:
        material.delete()
        messages.success(request, f"Material {material} borrado.")
        return redirect("inventario:materiales")

    contexto = {"titulo": "Borrar material", "material": material, "en_uso": en_uso}

    return render(request, "inventario/material_confirmar_borrar.html", contexto)

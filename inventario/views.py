from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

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


class MaterialCreateView(SuccessMessageMixin, CreateView):
    model = Material
    form_class = MaterialForm
    success_url = reverse_lazy("inventario:materiales")
    extra_context = {"titulo": "Nuevo material"}
    success_message = "Material %(nombre)s %(color)s creado."


class MaterialUpdateView(SuccessMessageMixin, UpdateView):
    model = Material
    form_class = MaterialForm
    success_url = reverse_lazy("inventario:materiales")
    extra_context = {"titulo": "Editar material"}
    success_message = "Material %(nombre)s %(color)s actualizado."


class MaterialDeleteView(DeleteView):
    model = Material
    template_name = "inventario/material_confirmar_borrar.html"
    success_url = reverse_lazy("inventario:materiales")
    extra_context = {"titulo": "Borrar material"}

    def form_valid(self, form):
        if self.object.cantidad_pedidos():
            return self.form_invalid(form)
        respuesta = super().form_valid(form)
        messages.success(self.request, f"Material {self.object} borrado.")
        return respuesta

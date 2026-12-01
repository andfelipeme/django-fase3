from django import forms
from django.core.exceptions import ValidationError

from .models import Pedido


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ["cliente", "pieza", "material", "cantidad"]

    def clean_cliente(self):
        cliente = self.cleaned_data["cliente"]
        return cliente.title()

    def clean_pieza(self):
        pieza = self.cleaned_data["pieza"]
        if pieza.lower().endswith((".stl", ".3mf")):
            return pieza.lower()

    def clean_cantidad(self):
        cantidad = self.cleaned_data["cantidad"]
        if cantidad > 50:
            raise ValidationError("Un pedido no puede tener más de 50 piezas.")
        return cantidad

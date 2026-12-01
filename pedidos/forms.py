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
        pieza = self.cleaned_data["pieza"].lower()
        if not pieza.endswith((".stl", ".3mf")):
            raise ValidationError("La pieza debe ser un archivo .stl o .3mf.")
        return pieza

    def clean_cantidad(self):
        cantidad = self.cleaned_data["cantidad"]
        if cantidad > 50:
            raise ValidationError("Un pedido no puede tener más de 50 piezas.")
        return cantidad

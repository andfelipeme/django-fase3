from django import forms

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

from django import forms
from django.core.exceptions import ValidationError

from .models import Material


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ["nombre", "color", "cantidad"]

    def clean_nombre(self):
        nombre = self.cleaned_data["nombre"]
        return nombre.upper()

    def clean_color(self):
        color = self.cleaned_data["color"]
        if not color.replace(" ", "").isalpha():
            raise ValidationError("El color solo puede tener letras.")
        return color.capitalize()

from django.db import models


class Material(models.Model):
    nombre = models.CharField(max_length=50)
    color = models.CharField(max_length=30)
    cantidad = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name_plural = "materiales"
        constraints = [
            models.UniqueConstraint(
                fields=["nombre", "color"],
                name="material_unico",
                violation_error_message="Ya existe un material con ese nombre y color.",
            ),
        ]

    def __str__(self):
        return f"{self.nombre} {self.color}"

    def cantidad_pedidos(self):
        return self.pedido_set.count()

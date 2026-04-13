from django.db import models


class ItemCarrito(models.Model):
    producto_id = models.IntegerField()
    nombre_producto = models.CharField(max_length=100)
    cantidad = models.IntegerField(default=1)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nombre_producto} x{self.cantidad}"

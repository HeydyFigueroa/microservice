from rest_framework import serializers
from .models import ItemCarrito
from decimal import Decimal

class ItemCarritoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemCarrito
        fields = ["id", "producto_id", "nombre_producto", "cantidad", "precio"]
        read_only_fields = ("id",)
    

class AgregarAlCarritoSerializer(serializers.Serializer):
    producto_id = serializers.IntegerField()
    cantidad = serializers.IntegerField(min_value=1)

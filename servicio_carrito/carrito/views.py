import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import ItemCarrito
from .serializers import ItemCarritoSerializer, AgregarAlCarritoSerializer

import microservice.servicio_carrito.carrito.constantes as cts


class AgregarAlCarritoView(APIView):

    @swagger_auto_schema(
        operation_description="Agregar un producto al carrito",
        request_body=AgregarAlCarritoSerializer,
        responses={
            201: ItemCarritoSerializer,
            404: "Producto no encontrado",
        }
    )
    def post(self, request):
        serializer = AgregarAlCarritoSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        producto_id = serializer.validated_data["producto_id"]
        cantidad = serializer.validated_data["cantidad"]

        respuesta = requests.get(f"{cts.URL_SERVICIO_PRODUCTOS}/{producto_id}/")

        if respuesta.status_code != 200:
            return Response(
                {"error": "El producto no existe en el servicio de productos."},
                status=status.HTTP_404_NOT_FOUND
            )

        datos_producto = respuesta.json()

        item = ItemCarrito.objects.create(
            producto_id=datos_producto["id"],
            nombre_producto=datos_producto["nombre"],
            precio=datos_producto["precio"],
            cantidad=cantidad,
        )

        return Response(
            ItemCarritoSerializer(item).data,
            status=status.HTTP_201_CREATED
        )

class ListaCarritoView(APIView):

    @swagger_auto_schema(
        operation_description="Obtener todos los productos del carrito",
        responses={200: ItemCarritoSerializer(many=True)}
    )
    def get(self, request):
        items = ItemCarrito.objects.all()
        serializer = ItemCarritoSerializer(items, many=True)
        return Response(serializer.data)
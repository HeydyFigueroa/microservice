from rest_framework import generics
from .models import Producto
from .serializers import ProductoSerializer


class ListaCrearProductosView(generics.ListCreateAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

class DetalleProductoView(generics.RetrieveAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    
class CrearProductoView(generics.CreateAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
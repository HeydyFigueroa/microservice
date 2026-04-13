from django.urls import path
from .views import ListaCrearProductosView, DetalleProductoView


urlpatterns = [
    path("productos/", ListaCrearProductosView.as_view(), name="productos"),
    path("productos/<int:pk>/", DetalleProductoView.as_view(), name="detalle-producto"),
]

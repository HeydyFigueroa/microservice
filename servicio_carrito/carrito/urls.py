from django.urls import path
from .views import AgregarAlCarritoView, ListaCarritoView


urlpatterns = [
    path("carrito/agregar/", AgregarAlCarritoView.as_view(), name="agregar-al-carrito"),
    path("carrito/", ListaCarritoView.as_view(), name="lista-carrito"),
]

from rest_framework import serializers
from .models import Categoria, Producto, ProductoImagen, ProductoVariante

class CategoriaSer(serializers.ModelSerializer):
    class Meta: model = Categoria; fields = "__all__"

class ProductoImagenSer(serializers.ModelSerializer):
    class Meta: model = ProductoImagen; fields = "__all__"

class ProductoVarianteSer(serializers.ModelSerializer):
    class Meta: model = ProductoVariante; fields = "__all__"

class ProductoSer(serializers.ModelSerializer):
    imagenes = ProductoImagenSer(many=True, read_only=True)
    variantes = ProductoVarianteSer(many=True, read_only=True)
    class Meta: model = Producto; fields = "__all__"

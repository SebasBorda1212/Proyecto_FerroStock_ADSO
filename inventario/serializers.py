from decimal import Decimal
from rest_framework import serializers
from .models import ProductoFerreteria


class ProductoFerreteriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductoFerreteria
        fields = [
            'id',
            'sku',
            'nombre_producto',
            'categoria',
            'marca',
            'precio_compra',
            'precio_venta',
            'stock_actual',
            'stock_minimo',
            'pasillo_ubicacion',
            'activo',
        ]

    def validate_precio_compra(self, value):
        if value < Decimal('0.00'):
            raise serializers.ValidationError('El precio de compra no puede ser negativo.')
        return value

    def validate_precio_venta(self, value):
        if value < Decimal('0.00'):
            raise serializers.ValidationError('El precio de venta no puede ser negativo.')
        return value


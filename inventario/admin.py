from django.contrib import admin
from .models import ProductoFerreteria


@admin.register(ProductoFerreteria)
class ProductoFerreteriaAdmin(admin.ModelAdmin):
    list_display = (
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
    )
    list_filter = ('categoria', 'activo', 'marca')
    search_fields = ('sku', 'nombre_producto', 'marca', 'pasillo_ubicacion')
    list_editable = ('stock_actual', 'activo')


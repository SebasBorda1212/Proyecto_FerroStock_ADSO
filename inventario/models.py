"""
modulo de modelos de datos (models.py)
define esquemas de pydantic y adaptadores para objectid de mongo db
nueva modificacion
"""

from django.db import models


class ProductoFerreteria(models.Model):
    class Categoria(models.TextChoices):
        HERRAMIENTAS_ELECTRICAS = 'Herramientas Eléctricas', 'Herramientas Eléctricas'
        PLOMERIA = 'Plomería', 'Plomería'
        PINTURAS = 'Pinturas', 'Pinturas'
        TORNILLERIA = 'Tornillería', 'Tornillería'

    sku = models.CharField(
        max_length=30,
        unique=True,
        verbose_name='SKU',
        help_text='Código único del producto (ej. FER-8842)',
    )
    nombre_producto = models.CharField(max_length=180, verbose_name='Nombre del producto')
    categoria = models.CharField(
        max_length=50,
        choices=Categoria.choices,
        verbose_name='Categoría',
    )
    marca = models.CharField(max_length=80, verbose_name='Marca')
    precio_compra = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name='Precio de compra',
    )
    precio_venta = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name='Precio de venta',
    )
    stock_actual = models.PositiveIntegerField(verbose_name='Stock actual')
    stock_minimo = models.PositiveIntegerField(verbose_name='Stock mínimo')
    pasillo_ubicacion = models.CharField(max_length=20, verbose_name='Pasillo / ubicación')
    activo = models.BooleanField(default=True, verbose_name='Activo')

    class Meta:
        db_table = 'producto_ferreteria'
        verbose_name = 'Producto de Ferretería'
        verbose_name_plural = 'Productos de Ferretería'
        ordering = ['id']

    def __str__(self):
        return f"{self.sku} - {self.nombre_producto}"


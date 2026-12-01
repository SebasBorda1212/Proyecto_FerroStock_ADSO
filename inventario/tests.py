from decimal import Decimal
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import ProductoFerreteria


class ProductoFerreteriaAPITests(APITestCase):
    def setUp(self):
        self.list_url = reverse('producto-list')
        self.productos_muestra = [
            {
                'sku': 'FER-8842',
                'nombre_producto': 'Taladro Percutor Inalámbrico 20V',
                'categoria': 'Herramientas Eléctricas',
                'marca': 'DeWalt',
                'precio_compra': '320000.00',
                'precio_venta': '459900.00',
                'stock_actual': 15,
                'stock_minimo': 4,
                'pasillo_ubicacion': 'P01-A2',
                'activo': True,
            },
            {
                'sku': 'FER-2104',
                'nombre_producto': 'Tubo PVC Presión 1/2 pulgada x 6m',
                'categoria': 'Plomería',
                'marca': 'Pavco',
                'precio_compra': '14500.00',
                'precio_venta': '22000.00',
                'stock_actual': 40,
                'stock_minimo': 10,
                'pasillo_ubicacion': 'P03-B1',
                'activo': True,
            },
            {
                'sku': 'FER-3310',
                'nombre_producto': 'Pintura Vinilo Tipo 1 Blanco Galón',
                'categoria': 'Pinturas',
                'marca': 'Pintuco',
                'precio_compra': '62000.00',
                'precio_venta': '89900.00',
                'stock_actual': 18,
                'stock_minimo': 5,
                'pasillo_ubicacion': 'P04-C3',
                'activo': True,
            },
            {
                'sku': 'FER-5099',
                'nombre_producto': 'Caja Tornillo Drywall 6x1 x 500 und',
                'categoria': 'Tornillería',
                'marca': 'Celo',
                'precio_compra': '11000.00',
                'precio_venta': '18500.00',
                'stock_actual': 3,
                'stock_minimo': 8,
                'pasillo_ubicacion': 'P02-D4',
                'activo': True,
            },
        ]

    def test_crear_cuatro_productos_y_filtrar_por_categoria(self):
        for payload in self.productos_muestra:
            response = self.client.post(self.list_url, payload, format='json')
            self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        self.assertEqual(ProductoFerreteria.objects.count(), 4)

        for categoria in ('Herramientas Eléctricas', 'Plomería', 'Pinturas', 'Tornillería'):
            res = self.client.get(self.list_url, {'categoria': categoria})
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)
            self.assertEqual(res.data[0]['categoria'], categoria)

    def test_valores_monetarios_y_stock_exactos(self):
        res = self.client.post(self.list_url, self.productos_muestra[0], format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        producto = ProductoFerreteria.objects.get(sku='FER-8842')
        self.assertEqual(producto.precio_compra, Decimal('320000.00'))
        self.assertEqual(producto.precio_venta, Decimal('459900.00'))
        self.assertEqual(producto.stock_actual, 15)
        self.assertEqual(producto.stock_minimo, 4)

    def test_sku_unico_y_categoria_valida(self):
        self.client.post(self.list_url, self.productos_muestra[0], format='json')
        dup = self.client.post(self.list_url, self.productos_muestra[0], format='json')
        self.assertEqual(dup.status_code, status.HTTP_400_BAD_REQUEST)

        invalid_cat = dict(self.productos_muestra[1], sku='FER-9999', categoria='Jardinería')
        res = self.client.post(self.list_url, invalid_cat, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

    def test_crear_producto_desde_django_admin(self):
        User.objects.create_superuser(
            username='admin',
            email='admin@ferrostock.com',
            password='AdminPassword2026*',
        )
        logged_in = self.client.login(username='admin', password='AdminPassword2026*')
        self.assertTrue(logged_in)

        add_url = reverse('admin:inventario_productoferreteria_add')
        response = self.client.post(add_url, self.productos_muestra[0], follow=True)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(ProductoFerreteria.objects.filter(sku='FER-8842').exists())


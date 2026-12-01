from django.db.models import F, Q
from django.http import HttpResponse
from rest_framework import viewsets
from .models import ProductoFerreteria
from .serializers import ProductoFerreteriaSerializer


def inicio_ferreteria(request):
    html = """
    <div style="font-family: Arial, sans-serif; max-width: 780px; margin: 40px auto; padding: 30px; border: 1px solid #e2e8f0; border-radius: 10px;">
        <h1>🛠️ Sistema de Control de Inventario y Ferretería - FerroStock_ADSO</h1>
        <p>Backend Django + Django REST Framework + MySQL 8.4 + phpMyAdmin con Docker Compose.</p>
        <h3>Endpoints principales:</h3>
        <ul style="line-height: 1.8;">
            <li><a href="/api/productos/">/api/productos/</a> — Listar (GET) y crear (POST) productos de ferretería</li>
            <li><a href="/api/productos/?categoria=Herramientas+El%C3%A9ctricas">/api/productos/?categoria=Herramientas Eléctricas</a> — Filtrar por Herramientas Eléctricas</li>
            <li><a href="/api/productos/?categoria=Plomer%C3%ADa">/api/productos/?categoria=Plomería</a> — Filtrar por Plomería</li>
            <li><a href="/api/productos/?categoria=Pinturas">/api/productos/?categoria=Pinturas</a> — Filtrar por Pinturas</li>
            <li><a href="/api/productos/?categoria=Torniller%C3%ADa">/api/productos/?categoria=Tornillería</a> — Filtrar por Tornillería</li>
            <li><a href="/admin/">/admin/</a> — Panel Administrativo Django</li>
        </ul>
    </div>
    """
    return HttpResponse(html)


class ProductoFerreteriaViewSet(viewsets.ModelViewSet):
    """API REST para gestionar el inventario de ProductoFerreteria."""

    serializer_class = ProductoFerreteriaSerializer
    queryset = ProductoFerreteria.objects.all()

    def get_serializer(self, *args, **kwargs):
        if isinstance(kwargs.get('data'), list):
            kwargs['many'] = True
        return super().get_serializer(*args, **kwargs)

    def get_queryset(self):
        queryset = super().get_queryset()
        params = self.request.query_params

        categoria = params.get('categoria')
        if categoria:
            queryset = queryset.filter(categoria__iexact=categoria.strip())

        marca = params.get('marca')
        if marca:
            queryset = queryset.filter(marca__icontains=marca.strip())

        sku = params.get('sku')
        if sku:
            queryset = queryset.filter(sku__iexact=sku.strip())

        activo = params.get('activo')
        if activo is not None:
            normalized = activo.strip().lower()
            if normalized in ('true', '1', 'si', 'yes'):
                queryset = queryset.filter(activo=True)
            elif normalized in ('false', '0', 'no'):
                queryset = queryset.filter(activo=False)

        stock_bajo = params.get('stock_bajo')
        if stock_bajo and stock_bajo.strip().lower() in ('true', '1', 'si', 'yes'):
            queryset = queryset.filter(stock_actual__lte=F('stock_minimo'))

        search = params.get('search')
        if search:
            term = search.strip()
            queryset = queryset.filter(
                Q(sku__icontains=term)
                | Q(nombre_producto__icontains=term)
                | Q(marca__icontains=term)
            )

        return queryset


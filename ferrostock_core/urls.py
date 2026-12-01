from django.contrib import admin
from django.urls import include, path
from inventario.views import inicio_ferreteria

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio_ferreteria, name='inicio_ferreteria'),
    path('api/', include('inventario.urls')),
]


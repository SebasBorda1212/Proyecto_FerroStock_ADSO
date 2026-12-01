from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import ProductoFerreteriaViewSet

router = DefaultRouter()
router.register(r'productos', ProductoFerreteriaViewSet, basename='producto')

urlpatterns = [
    path('', include(router.urls)),
]


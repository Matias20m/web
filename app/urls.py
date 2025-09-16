from django.urls import path, include
from rest_framework import routers
from .views import Modelo_1_ViewSet

router = routers.DefaultRouter()
router.register(r'modelo1', Modelo_1_ViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

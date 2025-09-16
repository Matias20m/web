from rest_framework import viewsets
from .models import Modelo_1
from .serializer import Modelo_1_Serializer

class Modelo_1_ViewSet(viewsets.ModelViewSet):
    queryset = Modelo_1.objects.all()
    serializer_class = Modelo_1_Serializer

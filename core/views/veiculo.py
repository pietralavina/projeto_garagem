from rest_framework import viewsets

from core.models.veiculo import Veiculo
from core.serializers.veiculo import VeiculoSerializer


class VeiculoViewSet(viewsets.ModelViewSet):
    queryset = Veiculo.objects.all()
    serializer_class = VeiculoSerializer

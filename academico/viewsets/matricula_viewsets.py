from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from academico.models.matricula import Matricula
from academico.serializers.matricula_serializers import MatriculaSerializer



class MatriculaViewSet(viewsets.ModelViewSet):
    queryset = Matricula.objects.all()
    serializer_class = MatriculaSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [filters.SearchFilter]

    search_fields = [
        
    ]

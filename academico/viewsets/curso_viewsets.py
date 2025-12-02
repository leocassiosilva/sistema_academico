from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from academico.paginations.paginations import StandardResultsSetPagination
from academico.serializers.curso_serializers import CursoSerializer

from ..models import Curso
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count

class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all().order_by('nome')
    serializer_class = CursoSerializer
    # permission_classes = [IsAuthenticated]

    # Backends de busca, ordenação e filtros
    filter_backends = [
        filters.SearchFilter, 
        filters.OrderingFilter,
    ]

    # Campos permitidos para busca
    search_fields = [
        'nome',
    ]
    
    # Campos permitidos para ordenação
    ordering_fields = [
        'id',
        'nome',
        'carga_horaria',
        'valor_inscricao',
        'status',
    ]
    pagination_class = StandardResultsSetPagination


    @action(detail=True, methods=['get'])
    def total_matriculas(self, request, pk=None):
        curso = (
            Curso.objects
            .annotate(total_matriculas=Count('matriculas'))
            .get(pk=pk)
        )

        return Response({
            'id': curso.id,
            'nome': curso.nome,
            'total_matriculas': curso.total_matriculas,
        })
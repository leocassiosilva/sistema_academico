from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from academico.paginations.paginations import StandardResultsSetPagination
from academico.serializers.aluno_serializers import AlunoSerializer
from ..models import Aluno
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import connection

class AlunoViewSet(viewsets.ModelViewSet):
    queryset = Aluno.objects.all().order_by("nome")
    serializer_class = AlunoSerializer
    # permission_classes = [IsAuthenticated]

    # Backends de busca, ordenação e filtros
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    # Campos permitidos para busca
    search_fields = [
        'nome',
        'email',
        'cpf',
    ]

    # Campos permitidos para ordenação
    ordering_fields = [
        'id',
        'nome',
        'email',
        'cpf',
    ]

    # Paginação padrão
    pagination_class = StandardResultsSetPagination


    @action(detail=True, methods=['get'], url_path='total-devido')
    def total_devido(self, request, pk=None):
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT 
                    a.id AS aluno_id,
                    a.nome,
                    COALESCE(SUM(c.valor_inscricao), 0) AS total_devido
                FROM academico_aluno a
                LEFT JOIN academico_matricula m 
                    ON m.aluno_id = a.id 
                    AND m.status_pagamento = 'pendente'
                LEFT JOIN academico_curso c 
                    ON c.id = m.curso_id
                WHERE a.id = %s
                GROUP BY a.id, a.nome;
            """, [pk])

            row = cursor.fetchone()

        data = {
            "aluno_id": row[0],
            "nome": row[1],
            "total_devido": float(row[2])
        }

        return Response(data)
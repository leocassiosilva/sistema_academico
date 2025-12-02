from rest_framework import serializers

from ..models import Aluno


class AlunoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aluno
        fields = [
            'id',
            'nome',
            'email',
            'cpf',
            'data_ingresso',
            'total_pago',
            'total_devido',
        ]

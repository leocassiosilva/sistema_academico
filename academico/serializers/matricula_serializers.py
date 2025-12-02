from rest_framework import serializers

from academico.models.matricula import Matricula



class MatriculaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Matricula
        fields = '__all__'
        read_only_fields = ['id', 'data_matricula']
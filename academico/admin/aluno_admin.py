
from django.contrib import admin

from ..models import Aluno


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'nome',
        'email',
        'cpf',
        'data_ingresso',
    ]

    search_fields = [
        'id',
        'nome',
    ]

    list_per_page = 12 
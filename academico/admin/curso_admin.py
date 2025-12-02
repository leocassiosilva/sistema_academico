from django.contrib import admin

from academico.models.matricula import Matricula

from ..models import Curso

class MatriculaInline(admin.TabularInline):
    model = Matricula
    autocomplete_fields = ['aluno']
    extra = 1

@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'nome',
        'carga_horaria',
        'valor_inscricao',
        'status',
    ]

    search_fields = [
        'id',
        'nome',
    ]

    list_filter = [
        'status',
    ]

    list_per_page = 12 
    inlines = [MatriculaInline]

from django.views.generic.list import ListView
from django.views.generic.edit import CreateView


from academico.models.curso import Curso

class CursoListView(ListView):
    template_name = "curso/list.html"
    model = Curso
    context_object_name = "cursos"
    ordering = ["id"]


class CursoCreateView(CreateView):
    model = Curso
    fields = ["nome", "carga_horaria", "valor_inscricao", "status"]
    template_name = "curso/create.html"
    success_url = "/curso/"
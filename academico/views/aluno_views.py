from django.views.generic import DetailView

from academico.models.aluno import Aluno
from academico.models.matricula import Matricula

class AlunoDetailView(DetailView):
    model = Aluno
    template_name = 'aluno/aluno_detail.html'
    context_object_name = 'aluno'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        aluno = self.get_object()
        context['matriculas'] = Matricula.objects.filter(aluno=aluno).select_related('curso')
        return context
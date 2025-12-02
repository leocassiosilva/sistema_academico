from django.views.generic import TemplateView
from academico.models.aluno import Aluno
from academico.models.curso import Curso
from academico.models.matricula import Matricula


class DashboardGeralView(TemplateView):
    template_name = "relatorios/dashboard_geral.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Total de alunos
        context["total_alunos"] = Aluno.objects.count()

        # Cursos ativos
        context["cursos_ativos"] = Curso.objects.filter(status="ativo").count()

        # Matrículas pagas
        context["matriculas_pagas"] = Matricula.objects.filter(status_pagamento="pago").count()

        # Matrículas pendentes
        context["matriculas_pendentes"] = Matricula.objects.filter(status_pagamento="pendente").count()

        return context
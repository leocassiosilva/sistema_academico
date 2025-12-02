from django.urls import path, include
from academico.views.curso_views import CursoCreateView, CursoListView
from academico.viewsets.curso_viewsets import CursoViewSet
from academico.viewsets.aluno_viewsets import AlunoViewSet
from academico.viewsets.matricula_viewsets import MatriculaViewSet
from rest_framework import routers



 
academico_router = routers.DefaultRouter()
academico_router.register(r"alunos", AlunoViewSet)
academico_router.register(r"cursos", CursoViewSet)
academico_router.register(r"matriculas", MatriculaViewSet)

urlpatterns = [
    path("", include(academico_router.urls)),
    path('curso/', CursoListView.as_view()),
    path('curso/create/', CursoCreateView.as_view()),

]


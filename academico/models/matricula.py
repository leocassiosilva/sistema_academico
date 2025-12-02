from django.db import models
from .aluno import Aluno
from .curso import Curso


class Matricula(models.Model):
    STATUS_CHOICES = (
        ("pago", "Pago"),
        ("pendente", "Pendente"),
    )

    aluno = models.ForeignKey(
        Aluno,
        on_delete=models.CASCADE,
        related_name="matriculas"
    )

    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name="matriculas"
    )

    data_matricula = models.DateField(auto_now_add=True)
    status_pagamento = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="pendente"
    )

    class Meta:
        unique_together = ("aluno", "curso")  
        ordering = ["-data_matricula"]

    def __str__(self):
        return f"{self.aluno.nome} em {self.curso.nome}"

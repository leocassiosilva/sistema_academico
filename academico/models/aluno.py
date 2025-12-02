from django.db import models

class Aluno(models.Model):
    nome = models.CharField(
        verbose_name='Nome',
        max_length=250,
    )
    email = models.EmailField(
        unique=True
    )
    cpf = models.CharField(
        max_length=14, 
        unique=True
    )
    data_ingresso = models.DateField(
        verbose_name='Data de Ingresso', 
    )

    @property
    def total_pago(self):
        return sum(
            m.curso.valor_inscricao
            for m in self.matriculas.filter(status_pagamento="pago")
        )

    @property
    def total_devido(self):
        return sum(
            m.curso.valor_inscricao
            for m in self.matriculas.filter(status_pagamento="pendente")
        )


    def __str__(self):
        '''Método que retorna a representação do objeto como string.'''
        return self.nome

    class Meta:
        '''Sub classe para definir meta atributos da classe principal.'''

        app_label = 'academico'
        verbose_name = 'Aluno'
        verbose_name_plural = 'Alunos'
        ordering = ["nome"]
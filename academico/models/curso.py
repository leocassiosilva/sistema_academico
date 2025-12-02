from django.db import models


class Curso(models.Model):
    STATUS_CHOICES = (
        ("ativo", "Ativo"),
        ("inativo", "Inativo"),
    )
    
    nome = models.CharField(
        verbose_name='Nome',
        max_length=250,
    )

    carga_horaria = models.PositiveIntegerField(
        verbose_name='Carga Horária (em horas)',
    )
    
    valor_inscricao = models.DecimalField(
        verbose_name='Valor da Inscrição',
        max_digits=10, decimal_places=2
    )
    
    status = models.CharField(
        max_length=10, 
        choices=STATUS_CHOICES, 
        default="ativo"
    )

    def __str__(self):
        '''Método que retorna a representação do objeto como string.'''
        return self.nome

    class Meta:
        '''Sub classe para definir meta atributos da classe principal.'''

        app_label = 'academico'
        verbose_name = 'Curso'
        verbose_name_plural = 'Cursos'
        ordering = ["nome"]
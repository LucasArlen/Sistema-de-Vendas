from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from core.models import TransacaoBase
from core.constants import FORMA_PAGAMENTO_CHOICES, CATEGORIA_DESPESA_CHOICES

class Despesa(TransacaoBase):
    categoria = models.CharField('Categoria', max_length=50, choices=CATEGORIA_DESPESA_CHOICES, default='outros')
    valor = models.DecimalField('Valor', max_digits=10, decimal_places=2, default=0)

    class Meta:
        verbose_name = 'Despesa'
        verbose_name_plural = 'Despesas'
        ordering = ['-data', '-hora']

    def __str__(self):
        return f'Despesa #{self.id} - {self.descricao} ({self.data.strftime("%d/%m/%Y")})'

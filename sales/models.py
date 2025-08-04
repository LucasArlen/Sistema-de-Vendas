from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from core.models import TransacaoBase
from core.constants import FORMA_PAGAMENTO_CHOICES, CATEGORIA_VENDA_CHOICES

class Venda(TransacaoBase):
    categoria = models.CharField('Categoria', max_length=50, choices=CATEGORIA_VENDA_CHOICES, default='produto')
    quantidade = models.IntegerField('Quantidade', default=1)
    valor_unitario = models.DecimalField('Valor Unitário', max_digits=10, decimal_places=2, default=0)
    valor_total = models.DecimalField('Valor Total', max_digits=10, decimal_places=2, default=0)
    cliente = models.CharField('Cliente', max_length=200, blank=True, null=True)
    vendedor = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name='Vendedor', related_name='vendas_vendedor')

    class Meta:
        verbose_name = 'Venda'
        verbose_name_plural = 'Vendas'
        ordering = ['-data', '-hora']

    def __str__(self):
        return f'Venda #{self.id} - {self.descricao} ({self.data.strftime("%d/%m/%Y")})'

    def save(self, *args, **kwargs):
        # Calcula o valor total automaticamente
        self.valor_total = self.quantidade * self.valor_unitario
        super().save(*args, **kwargs)

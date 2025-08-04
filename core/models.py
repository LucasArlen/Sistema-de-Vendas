from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from .constants import FORMA_PAGAMENTO_CHOICES

class SoftDeleteManager(models.Manager):
    """Manager que filtra objetos ativos por padrão"""
    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)

class SoftDeleteMixin(models.Model):
    """Mixin para implementar soft delete nos modelos"""
    is_active = models.BooleanField(default=True)
    
    # Managers
    objects = models.Manager()  # Manager padrão, retorna todos os objetos
    active_objects = SoftDeleteManager()  # Manager que retorna apenas objetos ativos
    
    class Meta:
        abstract = True
    
    def delete(self, *args, **kwargs):
        """Sobrescreve o método delete para implementar soft delete"""
        if kwargs.pop('hard_delete', False):
            # Se hard_delete=True, executa a exclusão permanente
            return super().delete(*args, **kwargs)
        else:
            # Caso contrário, faz soft delete
            self.is_active = False
            self.save(update_fields=['is_active'])
            return self, {}

class BaseModel(SoftDeleteMixin, models.Model):
    """
    Modelo base com campos comuns para todos os modelos
    """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class TransacaoBase(BaseModel):
    data = models.DateField('Data', default=timezone.now)
    hora = models.TimeField('Hora', default=timezone.now)
    descricao = models.CharField('Descrição', max_length=200)
    forma_pagamento = models.CharField('Forma de Pagamento', max_length=20, choices=FORMA_PAGAMENTO_CHOICES, default='dinheiro')
    observacoes = models.TextField('Observações', blank=True, null=True)
    usuario = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name='Usuário')

    class Meta:
        abstract = True
        ordering = ['-data', '-hora']

    def __str__(self):
        return f'{self.__class__.__name__} #{self.id} - {self.descricao} ({self.data.strftime("%d/%m/%Y")})'

class Category(BaseModel):
    """
    Categoria para produtos e serviços
    """
    name = models.CharField('Nome', max_length=100)
    description = models.TextField('Descrição', blank=True)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['name']

    def __str__(self):
        return self.name

class Customer(BaseModel):
    """
    Cliente da loja
    """
    name = models.CharField('Nome', max_length=100)
    email = models.EmailField('Email', blank=True)
    phone = models.CharField('Telefone', max_length=20, blank=True)

    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        ordering = ['name']

    def __str__(self):
        return self.name

class PaymentMethod(BaseModel):
    """
    Métodos de pagamento disponíveis
    """
    name = models.CharField('Nome', max_length=100)
    description = models.TextField('Descrição', blank=True)

    class Meta:
        verbose_name = 'Forma de Pagamento'
        verbose_name_plural = 'Formas de Pagamento'
        ordering = ['name']

    def __str__(self):
        return self.name

from django import forms
from .models import Despesa
from core.forms import BaseModelForm

class DespesaForm(BaseModelForm):
    class Meta:
        model = Despesa
        fields = [
            'data',
            'hora',
            'descricao',
            'categoria',
            'valor',
            'forma_pagamento',
            'observacoes'
        ]
        # Os widgets são configurados automaticamente pelo BaseModelForm
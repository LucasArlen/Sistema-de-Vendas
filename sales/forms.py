from django import forms
from .models import Venda
from core.forms import BaseModelForm

class VendaForm(BaseModelForm):
    class Meta:
        model = Venda
        fields = [
            'data',
            'hora',
            'descricao',
            'categoria',
            'quantidade',
            'valor_unitario',
            'forma_pagamento',
            'cliente',
            'observacoes'
        ]
        # Os widgets são configurados automaticamente pelo BaseModelForm
from django import forms
from django.utils import timezone
from .models import Venda
from core.forms import BaseModelForm
from core.constants import CATEGORIA_VENDA_CHOICES, FORMA_PAGAMENTO_CHOICES

class VendaForm(BaseModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Reconfigurar o campo categoria após o mixin
        self.fields['categoria'] = forms.ChoiceField(
            choices=CATEGORIA_VENDA_CHOICES,
            widget=forms.Select(attrs={'class': 'form-control'}),
            label='Categoria',
            initial='produto'
        )
        # Reconfigurar o campo forma_pagamento após o mixin
        self.fields['forma_pagamento'] = forms.ChoiceField(
            choices=FORMA_PAGAMENTO_CHOICES,
            widget=forms.Select(attrs={'class': 'form-control'}),
            label='Forma de Pagamento',
            initial='dinheiro'
        )
        # Configurar o campo data para preenchimento automático
        local_now = timezone.localtime(timezone.now())
        current_date = local_now.date()
        self.fields['data'].widget = forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
        # Se for um novo registro, preencher com a data atual
        if not self.instance.pk:
            self.fields['data'].initial = current_date
        
        # Configurar o campo hora para permitir edição
        current_time = local_now.time()
        self.fields['hora'].widget = forms.TimeInput(attrs={
            'class': 'form-control',
            'type': 'time',
            'value': current_time.strftime('%H:%M:%S') if not self.instance.pk else ''
        })
        # Se for um novo registro, preencher com a hora atual
        if not self.instance.pk:
            self.fields['hora'].initial = current_time
    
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
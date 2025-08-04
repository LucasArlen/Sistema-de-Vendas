from django import forms
from django.utils import timezone

class TransacaoFormMixin:
    """Mixin para configuração automática de widgets em formulários de transação"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._configure_widgets()
    
    def _configure_widgets(self):
        """Configura automaticamente os widgets baseado no tipo de campo"""
        for field_name, field in self.fields.items():
            if isinstance(field, forms.DateField):
                field.widget = forms.DateInput(attrs={
                    'class': 'form-control', 
                    'type': 'date',
                    'value': timezone.now().date() if field_name == 'data' else ''
                })
            elif isinstance(field, forms.TimeField):
                field.widget = forms.TimeInput(attrs={
                    'class': 'form-control', 
                    'type': 'time',
                    'value': timezone.now().time() if field_name == 'hora' else ''
                })
            elif isinstance(field, forms.CharField):
                if not getattr(field, 'choices', None) or not field.choices:
                    if field_name == 'observacoes':
                        field.widget = forms.Textarea(attrs={
                            'class': 'form-control', 
                            'rows': 3,
                            'placeholder': 'Observações adicionais...'
                        })
                    else:
                        field.widget = forms.TextInput(attrs={
                            'class': 'form-control',
                            'placeholder': f'Digite o {field.label.lower()}...'
                        })
            elif isinstance(field, forms.ChoiceField):
                field.widget = forms.Select(attrs={
                    'class': 'form-control'
                })
            elif isinstance(field, forms.DecimalField):
                field.widget = forms.NumberInput(attrs={
                    'class': 'form-control', 
                    'step': '0.01',
                    'min': '0'
                })
            elif isinstance(field, forms.IntegerField):
                field.widget = forms.NumberInput(attrs={
                    'class': 'form-control', 
                    'min': '1'
                })
            elif isinstance(field, forms.EmailField):
                field.widget = forms.EmailInput(attrs={
                    'class': 'form-control',
                    'placeholder': 'exemplo@email.com'
                })

class BaseModelForm(TransacaoFormMixin, forms.ModelForm):
    """Formulário base que herda do TransacaoFormMixin"""
    pass 
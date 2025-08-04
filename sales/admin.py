from django.contrib import admin
from .models import Venda

@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = ('id', 'data', 'hora', 'descricao', 'categoria', 'quantidade', 'valor_unitario', 'valor_total', 'forma_pagamento', 'cliente', 'vendedor')
    list_filter = ('categoria', 'forma_pagamento', 'vendedor', 'data')
    search_fields = ('id', 'descricao', 'cliente', 'observacoes')
    readonly_fields = ('valor_total', 'created_at')
    ordering = ('-data', '-hora')

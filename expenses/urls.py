from django.urls import path
from core.urls import generate_model_urls
from .views import (
    DespesaListView, DespesaCreateView, DespesaUpdateView,
    DespesaDeleteView, DespesaDetailView
)

app_name = 'expenses'

urlpatterns = generate_model_urls(
    'despesas', # Prefixo para gerar nomes de URL como 'despesas_list'
    DespesaListView,
    DespesaCreateView,
    DespesaDetailView,
    DespesaUpdateView,
    DespesaDeleteView
)
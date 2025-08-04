from django.urls import path
from core.urls import generate_model_urls
from .views import (
    VendaListView, VendaCreateView, VendaUpdateView,
    VendaDeleteView, VendaDetailView, VendaInativaListView
)

app_name = 'sales'

# Padrões adicionais específicos de vendas
extra_patterns = [
    path('canceladas/', VendaInativaListView.as_view(), name='inativas'),
]

urlpatterns = generate_model_urls(
    'vendas', # Prefixo para gerar nomes de URL como 'vendas_list'
    VendaListView,
    VendaCreateView,
    VendaDetailView,
    VendaUpdateView,
    VendaDeleteView,
    extra_patterns
)
from django.urls import path, include
from . import views

app_name = 'core'

# Função auxiliar para gerar padrões de URL comuns para modelos
def generate_model_urls(prefix, list_view, create_view, detail_view, update_view, delete_view, extra_patterns=None):
    """Gera padrões de URL comuns para modelos (CRUD)
    
    Args:
        prefix: Prefixo da URL (ex: 'categories')
        list_view: View de listagem
        create_view: View de criação
        detail_view: View de detalhes
        update_view: View de atualização
        delete_view: View de exclusão
        extra_patterns: Padrões adicionais específicos do modelo
        
    Returns:
        Lista de padrões de URL
    """
    patterns = [
        path(f'{prefix}/', list_view.as_view(), name=f'{prefix}_list'),
        path(f'{prefix}/create/', create_view.as_view(), name=f'{prefix}_create'),
        path(f'{prefix}/<int:pk>/', detail_view.as_view(), name=f'{prefix}_detail'),
        path(f'{prefix}/<int:pk>/update/', update_view.as_view(), name=f'{prefix}_update'),
        path(f'{prefix}/<int:pk>/delete/', delete_view.as_view(), name=f'{prefix}_delete'),
    ]
    
    if extra_patterns:
        patterns.extend(extra_patterns)
        
    return patterns

urlpatterns = [
    path('', views.home, name='home'),
    
    # URLs de Categorias
    *generate_model_urls(
        'categories',
        views.CategoryListView,
        views.CategoryCreateView,
        views.CategoryDetailView,
        views.CategoryUpdateView,
        views.CategoryDeleteView
    ),
    
    # URLs de Clientes
    *generate_model_urls(
        'customers',
        views.CustomerListView,
        views.CustomerCreateView,
        views.CustomerDetailView,
        views.CustomerUpdateView,
        views.CustomerDeleteView
    ),
    
    # URLs de Formas de Pagamento
    *generate_model_urls(
        'payment-methods',
        views.PaymentMethodListView,
        views.PaymentMethodCreateView,
        views.PaymentMethodDetailView,
        views.PaymentMethodUpdateView,
        views.PaymentMethodDeleteView
    ),
]
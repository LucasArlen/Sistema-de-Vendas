from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy
from core.views import (
    TransacaoListView, TransacaoCreateView, TransacaoUpdateView,
    TransacaoDeleteView, TransacaoDetailView
)
from .models import Venda
from .forms import VendaForm

# Create your views here.

class VendaListView(TransacaoListView):
    model = Venda
    template_name = 'sales/venda_list.html'
    context_object_name = 'vendas'
    title = 'Vendas'
    success_message = 'Venda listada com sucesso!'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['create_url'] = 'sales:vendas_create'
        context['detail_url'] = 'sales:vendas_detail'
        context['update_url'] = 'sales:vendas_update'
        context['delete_url'] = 'sales:vendas_delete'
        return context

class VendaCreateView(TransacaoCreateView):
    model = Venda
    form_class = VendaForm
    template_name = 'sales/venda_form.html'
    success_url = reverse_lazy('sales:vendas_list')
    title = 'Nova Venda'
    success_message = 'Venda registrada com sucesso!'

    def form_valid(self, form):
        form.instance.vendedor = self.request.user
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['back_url'] = 'sales:vendas_list'
        context['cancel_url'] = 'sales:vendas_list'
        return context

class VendaUpdateView(TransacaoUpdateView):
    model = Venda
    form_class = VendaForm
    template_name = 'sales/venda_form.html'
    success_url = reverse_lazy('sales:vendas_list')
    title = 'Editar Venda'
    success_message = 'Venda atualizada com sucesso!'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['back_url'] = 'sales:vendas_list'
        context['cancel_url'] = 'sales:vendas_list'
        return context

class VendaDeleteView(TransacaoDeleteView):
    model = Venda
    template_name = 'sales/venda_confirm_delete.html'
    success_url = reverse_lazy('sales:vendas_list')
    success_message = 'Venda cancelada com sucesso!'
    title = 'Excluir Venda'

class VendaDetailView(TransacaoDetailView):
    model = Venda
    template_name = 'sales/venda_detail.html'
    context_object_name = 'venda'
    title = 'Detalhes da Venda'

class VendaInativaListView(TransacaoListView):
    model = Venda
    template_name = 'sales/venda_inativa_list.html'
    context_object_name = 'vendas'
    title = 'Vendas Canceladas'

    def get_queryset(self):
        # Usar o manager objects (padrão) e filtrar por is_active=False
        return Venda.objects.filter(is_active=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['create_url'] = 'sales:vendas_create'
        context['detail_url'] = 'sales:vendas_detail'
        context['update_url'] = 'sales:vendas_update'
        context['delete_url'] = 'sales:vendas_delete'
        return context

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy
from core.views import (
    TransacaoListView, TransacaoCreateView, TransacaoUpdateView,
    TransacaoDeleteView, TransacaoDetailView
)
from .models import Despesa
from .forms import DespesaForm

# Create your views here.

class DespesaListView(TransacaoListView):
    model = Despesa
    template_name = 'expenses/despesa_list.html'
    context_object_name = 'despesas'
    title = 'Despesas'
    success_message = 'Despesa listada com sucesso!'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['create_url'] = 'expenses:despesas_create'
        context['detail_url'] = 'expenses:despesas_detail'
        context['update_url'] = 'expenses:despesas_update'
        context['delete_url'] = 'expenses:despesas_delete'
        return context

class DespesaCreateView(TransacaoCreateView):
    model = Despesa
    form_class = DespesaForm
    template_name = 'expenses/despesa_form.html'
    success_url = reverse_lazy('expenses:despesas_list')
    title = 'Nova Despesa'
    success_message = 'Despesa registrada com sucesso!'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['back_url'] = 'expenses:despesas_list'
        context['cancel_url'] = 'expenses:despesas_list'
        return context

class DespesaUpdateView(TransacaoUpdateView):
    model = Despesa
    form_class = DespesaForm
    template_name = 'expenses/despesa_form.html'
    success_url = reverse_lazy('expenses:despesas_list')
    title = 'Editar Despesa'
    success_message = 'Despesa atualizada com sucesso!'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['back_url'] = 'expenses:despesas_list'
        context['cancel_url'] = 'expenses:despesas_list'
        return context

class DespesaDeleteView(TransacaoDeleteView):
    model = Despesa
    template_name = 'expenses/despesa_confirm_delete.html'
    success_url = reverse_lazy('expenses:despesas_list')
    success_message = 'Despesa excluída com sucesso!'
    title = 'Excluir Despesa'

class DespesaDetailView(TransacaoDetailView):
    model = Despesa
    template_name = 'expenses/despesa_detail.html'
    context_object_name = 'despesa'
    title = 'Detalhes da Despesa'

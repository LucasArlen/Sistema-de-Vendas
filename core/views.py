from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Category, Customer, PaymentMethod

# Mixin base para operações CRUD
class CRUDMixin:
    """Mixin base para operações CRUD comuns"""
    # Removido form_valid para evitar conflito com DeleteView
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, self.success_message)
        return super().delete(request, *args, **kwargs)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = self.title
        return context

# Views para Categorias
class CategoryListView(LoginRequiredMixin, CRUDMixin, ListView):
    model = Category
    template_name = 'core/category_list.html'
    context_object_name = 'categories'
    paginate_by = 10
    title = 'Categorias'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['create_url'] = 'core:categories_create'
        return context

class CategoryCreateView(LoginRequiredMixin, CRUDMixin, CreateView):
    model = Category
    template_name = 'core/category_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('core:categories_list')
    title = 'Nova Categoria'
    success_message = 'Categoria criada com sucesso!'

class CategoryUpdateView(LoginRequiredMixin, CRUDMixin, UpdateView):
    model = Category
    template_name = 'core/category_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('core:categories_list')
    title = 'Editar Categoria'
    success_message = 'Categoria atualizada com sucesso!'

class CategoryDeleteView(LoginRequiredMixin, CRUDMixin, DeleteView):
    model = Category
    template_name = 'core/category_confirm_delete.html'
    success_url = reverse_lazy('core:categories_list')
    title = 'Excluir Categoria'
    success_message = 'Categoria excluída com sucesso!'

class CategoryDetailView(LoginRequiredMixin, CRUDMixin, DetailView):
    model = Category
    template_name = 'core/category_detail.html'
    context_object_name = 'category'
    title = 'Detalhes da Categoria'

# Views para Clientes
class CustomerListView(LoginRequiredMixin, CRUDMixin, ListView):
    model = Customer
    template_name = 'core/customer_list.html'
    context_object_name = 'customers'
    paginate_by = 10
    title = 'Clientes'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['create_url'] = 'core:customers_create'
        return context

class CustomerCreateView(LoginRequiredMixin, CRUDMixin, CreateView):
    model = Customer
    template_name = 'core/customer_form.html'
    fields = ['name', 'email', 'phone']
    success_url = reverse_lazy('core:customers_list')
    title = 'Novo Cliente'
    success_message = 'Cliente criado com sucesso!'

class CustomerUpdateView(LoginRequiredMixin, CRUDMixin, UpdateView):
    model = Customer
    template_name = 'core/customer_form.html'
    fields = ['name', 'email', 'phone']
    success_url = reverse_lazy('core:customers_list')
    title = 'Editar Cliente'
    success_message = 'Cliente atualizado com sucesso!'

class CustomerDeleteView(LoginRequiredMixin, CRUDMixin, DeleteView):
    model = Customer
    template_name = 'core/customer_confirm_delete.html'
    success_url = reverse_lazy('core:customers_list')
    title = 'Excluir Cliente'
    success_message = 'Cliente excluído com sucesso!'

class CustomerDetailView(LoginRequiredMixin, CRUDMixin, DetailView):
    model = Customer
    template_name = 'core/customer_detail.html'
    context_object_name = 'customer'
    title = 'Detalhes do Cliente'

# Views para Métodos de Pagamento
class PaymentMethodListView(LoginRequiredMixin, CRUDMixin, ListView):
    model = PaymentMethod
    template_name = 'core/payment_method_list.html'
    context_object_name = 'payment_methods'
    paginate_by = 10
    title = 'Formas de Pagamento'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['create_url'] = 'core:payment-methods_create'
        return context

class PaymentMethodCreateView(LoginRequiredMixin, CRUDMixin, CreateView):
    model = PaymentMethod
    template_name = 'core/payment_method_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('core:payment-methods_list')
    title = 'Nova Forma de Pagamento'
    success_message = 'Método de pagamento criado com sucesso!'

class PaymentMethodUpdateView(LoginRequiredMixin, CRUDMixin, UpdateView):
    model = PaymentMethod
    template_name = 'core/payment_method_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('core:payment-methods_list')
    title = 'Editar Forma de Pagamento'
    success_message = 'Método de pagamento atualizado com sucesso!'

class PaymentMethodDeleteView(LoginRequiredMixin, CRUDMixin, DeleteView):
    model = PaymentMethod
    template_name = 'core/payment_method_confirm_delete.html'
    success_url = reverse_lazy('core:payment-methods_list')
    title = 'Excluir Forma de Pagamento'
    success_message = 'Método de pagamento excluído com sucesso!'

class PaymentMethodDetailView(LoginRequiredMixin, CRUDMixin, DetailView):
    model = PaymentMethod
    template_name = 'core/payment_method_detail.html'
    context_object_name = 'payment_method'
    title = 'Detalhes da Forma de Pagamento'

# Mixin para transações
class TransacaoCRUDMixin(CRUDMixin):
    """Mixin específico para transações (vendas e despesas)"""
    
    def form_valid(self, form):
        # Método comum para salvar o usuário nas transações
        # Verificar se o form tem instance (CreateView e UpdateView)
        if hasattr(form, 'instance'):
            form.instance.usuario = self.request.user
        response = super().form_valid(form)
        messages.success(self.request, self.success_message)
        return response

# Views base para transações
class TransacaoListView(LoginRequiredMixin, TransacaoCRUDMixin, ListView):
    template_name = None
    context_object_name = 'items'
    paginate_by = 10
    
    def get_queryset(self):
        # Usar o manager active_objects para mostrar apenas itens ativos
        return self.model.active_objects.all()

class TransacaoCreateView(LoginRequiredMixin, TransacaoCRUDMixin, CreateView):
    template_name = None

class TransacaoUpdateView(LoginRequiredMixin, TransacaoCRUDMixin, UpdateView):
    template_name = None

class TransacaoDeleteView(LoginRequiredMixin, TransacaoCRUDMixin, DeleteView):
    template_name = None
    
    def delete(self, request, *args, **kwargs):
        # Usa o método delete do modelo que implementa soft delete
        self.object = self.get_object()
        self.object.delete()
        messages.success(self.request, self.success_message)
        return redirect(self.success_url)

class TransacaoDetailView(LoginRequiredMixin, TransacaoCRUDMixin, DetailView):
    template_name = None
    context_object_name = 'item'

# View de redirecionamento
@login_required
def home(request):
    return redirect('sales:vendas_list')

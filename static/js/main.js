// Mercatta - Sistema Moderno de Vendas
// JavaScript principal para funcionalidades interativas

document.addEventListener('DOMContentLoaded', function() {
    // Inicializar tooltips do Bootstrap
    initializeTooltips();
    
    // Inicializar funcionalidades de tabela
    initializeTableFeatures();
    
    // Inicializar animações
    initializeAnimations();
    
    // Inicializar confirmações de exclusão
    initializeDeleteConfirmations();
    
    // Inicializar busca em tempo real
    initializeSearch();
});

// Inicializar tooltips
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// Funcionalidades de tabela
function initializeTableFeatures() {
    // Hover effect nas linhas da tabela
    const tableRows = document.querySelectorAll('.table tbody tr');
    tableRows.forEach(row => {
        row.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.01)';
            this.style.transition = 'all 0.2s ease';
        });
        
        row.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
        });
    });
    
    // Adicionar loading state nos botões
    const actionButtons = document.querySelectorAll('.btn-group .btn');
    actionButtons.forEach(button => {
        button.addEventListener('click', function() {
            if (!this.classList.contains('btn-danger')) {
                this.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';
            }
        });
    });
}

// Inicializar animações
function initializeAnimations() {
    // Animação de entrada para cards
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
    });
    
    // Animação para badges
    const badges = document.querySelectorAll('.badge');
    badges.forEach(badge => {
        badge.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.1)';
            this.style.transition = 'transform 0.2s ease';
        });
        
        badge.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
        });
    });
}

// Confirmações de exclusão
function initializeDeleteConfirmations() {
    const deleteButtons = document.querySelectorAll('.btn-outline-danger, .btn-danger');
    deleteButtons.forEach(button => {
        if (button.href && button.href.includes('delete')) {
            button.addEventListener('click', function(e) {
                e.preventDefault();
                
                const modal = createConfirmationModal(
                    'Confirmar Exclusão',
                    'Tem certeza que deseja excluir este registro? Esta ação não pode ser desfeita.',
                    'Excluir',
                    'btn-danger',
                    this.href
                );
                
                document.body.appendChild(modal);
                const bsModal = new bootstrap.Modal(modal);
                bsModal.show();
                
                modal.addEventListener('hidden.bs.modal', function() {
                    document.body.removeChild(modal);
                });
            });
        }
    });
}

// Criar modal de confirmação
function createConfirmationModal(title, message, confirmText, confirmClass, actionUrl) {
    const modal = document.createElement('div');
    modal.className = 'modal fade';
    modal.innerHTML = `
        <div class="modal-dialog modal-dialog-centered">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title">
                        <i class="fas fa-exclamation-triangle text-warning me-2"></i>
                        ${title}
                    </h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                </div>
                <div class="modal-body">
                    <p>${message}</p>
                </div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">
                        <i class="fas fa-times me-2"></i>Cancelar
                    </button>
                    <a href="${actionUrl}" class="btn ${confirmClass}">
                        <i class="fas fa-trash me-2"></i>${confirmText}
                    </a>
                </div>
            </div>
        </div>
    `;
    return modal;
}

// Busca em tempo real (se houver campo de busca)
function initializeSearch() {
    const searchInput = document.querySelector('#search-input');
    if (searchInput) {
        let searchTimeout;
        
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            const query = this.value.toLowerCase();
            
            searchTimeout = setTimeout(() => {
                filterTableRows(query);
            }, 300);
        });
    }
}

// Filtrar linhas da tabela
function filterTableRows(query) {
    const tableRows = document.querySelectorAll('.table tbody tr');
    
    tableRows.forEach(row => {
        const text = row.textContent.toLowerCase();
        if (text.includes(query)) {
            row.style.display = '';
            row.classList.add('animate__animated', 'animate__fadeIn');
        } else {
            row.style.display = 'none';
        }
    });
}

// Função para mostrar notificações toast
function showToast(message, type = 'success') {
    const toastContainer = getOrCreateToastContainer();
    
    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-white bg-${type} border-0`;
    toast.setAttribute('role', 'alert');
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">
                <i class="fas fa-${type === 'success' ? 'check' : 'exclamation-triangle'} me-2"></i>
                ${message}
            </div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;
    
    toastContainer.appendChild(toast);
    const bsToast = new bootstrap.Toast(toast);
    bsToast.show();
    
    toast.addEventListener('hidden.bs.toast', function() {
        toastContainer.removeChild(toast);
    });
}

// Obter ou criar container de toasts
function getOrCreateToastContainer() {
    let container = document.querySelector('.toast-container');
    if (!container) {
        container = document.createElement('div');
        container.className = 'toast-container position-fixed top-0 end-0 p-3';
        container.style.zIndex = '1055';
        document.body.appendChild(container);
    }
    return container;
}

// Função para loading states
function setLoadingState(element, loading = true) {
    if (loading) {
        element.disabled = true;
        element.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Carregando...';
    } else {
        element.disabled = false;
        // Restaurar conteúdo original (deve ser implementado conforme necessário)
    }
}

// Exportar funções para uso global
window.MercattaJS = {
    showToast,
    setLoadingState,
    createConfirmationModal
};
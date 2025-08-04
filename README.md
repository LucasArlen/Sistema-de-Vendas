# 🚀 Sistema Mercatta

**Sistema de Gestão Comercial - Django Web Application**

---

## 📋 Sobre o Projeto

O **Sistema Mercatta** é uma aplicação web completa para gestão comercial, desenvolvida em Django. Permite controlar vendas, despesas, clientes e métodos de pagamento de forma eficiente e organizada.

### ✨ Principais Funcionalidades

- 💰 **Gestão de Vendas** - Registro completo com soft delete
- 📊 **Controle de Despesas** - Organização por categorias
- 👥 **Cadastro de Clientes** - Informações centralizadas
- 🏷️ **Categorias** - Organização de produtos/serviços
- 💳 **Métodos de Pagamento** - Controle de formas de pagamento
- 🔐 **Autenticação** - Sistema seguro de login/logout
- 📱 **Interface Responsiva** - Bootstrap 5

---

## 🛠️ Tecnologias Utilizadas

- **Backend**: Django 5.1.7
- **Frontend**: Bootstrap 5 + HTML/CSS/JS
- **Banco de Dados**: SQLite (desenvolvimento) / PostgreSQL (produção)
- **Formulários**: Django Crispy Forms
- **Análise de Dados**: Pandas
- **Autenticação**: Django Auth System

---

## 🚀 Instalação e Configuração

### Pré-requisitos
- Python 3.8+
- pip
- virtualenv (recomendado)

### Passos para Instalação

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seu-usuario/mercatta-app.git
   cd mercatta-app
   ```

2. **Crie e ative o ambiente virtual:**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure o banco de dados:**
   ```bash
   python manage.py migrate
   ```

5. **Crie um superusuário (opcional):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Execute o servidor:**
   ```bash
   python manage.py runserver
   ```

7. **Acesse a aplicação:**
   - Sistema: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

---

## 📁 Estrutura do Projeto

```
Mercatta App/
├── 🏢 core/           # Módulo central (categorias, clientes, métodos pagamento)
├── 💰 sales/          # Gestão de vendas
├── 📊 expenses/       # Controle de despesas
├── 👤 users/          # Autenticação e usuários
├── 📈 dashboard/      # Painel de controle (futuro)
├── 🎨 templates/      # Templates HTML organizados
├── 📦 static/         # Arquivos estáticos (CSS, JS)
├── ⚙️ mercatta/       # Configurações Django
└── 📄 manage.py       # Script de gerenciamento
```

---

## 🎯 Funcionalidades Implementadas

### ✅ MVP Atual
- [x] Sistema completo de vendas com soft delete
- [x] Gestão de despesas por categoria
- [x] Cadastro de clientes e métodos de pagamento
- [x] Interface responsiva e intuitiva
- [x] Autenticação e controle de acesso
- [x] Validação robusta de formulários

### 🔄 Próximas Funcionalidades
- [ ] Dashboard com métricas e gráficos
- [ ] Relatórios em PDF/CSV
- [ ] API REST para integrações
- [ ] Filtros avançados e busca
- [ ] Sistema de notificações

---

## 📚 Documentação

- **[MVP Completo](MVP_COMPLETO.md)** - Documentação detalhada do produto
- **[Otimizações](OPTIMIZATIONS.md)** - Histórico de melhorias técnicas

---

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 👨‍💻 Autor

**Lucas Arlen**
- GitHub: [@seu-usuario](https://github.com/seu-usuario)
- LinkedIn: [Seu Perfil](https://linkedin.com/in/seu-perfil)

---

⭐ **Se este projeto foi útil para você, considere dar uma estrela!**
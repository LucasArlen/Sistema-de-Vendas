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
- pip (gerenciador de pacotes Python)

### Passos para instalação

1. **Clone o repositório**
   ```bash
   git clone https://github.com/LucasArlen/Sistema-de-Vendas.git
   cd Sistema-de-Vendas
   ```

2. **Crie um ambiente virtual**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # ou
   venv\Scripts\activate     # Windows
   ```

3. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as variáveis de ambiente**
   ```bash
   # Copie o arquivo de exemplo
   cp .env.example .env
   
   # Edite o arquivo .env e configure:
   # - SECRET_KEY: Gere uma nova chave secreta
   # - DEBUG: True para desenvolvimento, False para produção
   # - ALLOWED_HOSTS: Hosts permitidos (separados por vírgula)
   ```
   
   **⚠️ IMPORTANTE:** Nunca commite o arquivo `.env` no Git! Ele contém informações sensíveis.

5. **Execute as migrações**
   ```bash
   python manage.py migrate
   ```

6. **Crie um superusuário (opcional)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Execute o servidor de desenvolvimento**
   ```bash
   python manage.py runserver
   ```

8. **Acesse a aplicação**
   - Abra seu navegador e vá para `http://127.0.0.1:8000/`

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
# 🔒 Guia de Segurança - Sistema Mercatta

## ⚠️ Problema Identificado e Resolvido

### O que aconteceu?
A `SECRET_KEY` do Django foi acidentalmente commitada no repositório Git, expondo informações sensíveis.

### Medidas tomadas:
1. ✅ **Remoção da SECRET_KEY hardcoded** do `settings.py`
2. ✅ **Implementação de variáveis de ambiente** com `python-decouple`
3. ✅ **Geração de nova SECRET_KEY** segura
4. ✅ **Configuração do .gitignore** para proteger arquivos `.env`
5. ✅ **Criação de template** `.env.example`
6. ✅ **Atualização da documentação** com instruções de segurança

## 🛡️ Boas Práticas de Segurança

### 1. Variáveis de Ambiente
- **NUNCA** commite arquivos `.env` no Git
- Use `.env.example` como template sem valores sensíveis
- Mantenha diferentes arquivos `.env` para cada ambiente (dev, staging, prod)

### 2. SECRET_KEY
- Gere uma nova SECRET_KEY para cada ambiente
- Use chaves longas e complexas (50+ caracteres)
- Nunca reutilize SECRET_KEYs entre projetos

### 3. Configurações por Ambiente
```bash
# Desenvolvimento
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Produção
DEBUG=False
ALLOWED_HOSTS=seudominio.com,www.seudominio.com
```

### 4. Banco de Dados
- Use SQLite apenas para desenvolvimento
- Configure PostgreSQL/MySQL para produção
- Nunca commite arquivos de banco de dados

## 🔧 Como Gerar uma Nova SECRET_KEY

```python
# No terminal do Django
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## 📋 Checklist de Segurança

- [ ] Arquivo `.env` está no `.gitignore`
- [ ] SECRET_KEY não está hardcoded no código
- [ ] DEBUG=False em produção
- [ ] ALLOWED_HOSTS configurado corretamente
- [ ] Banco de dados protegido com credenciais seguras
- [ ] Dependências atualizadas regularmente
- [ ] Logs não expõem informações sensíveis

## 🚨 Em Caso de Exposição de Credenciais

1. **Imediatamente:**
   - Gere novas credenciais
   - Atualize todas as configurações
   - Revogue credenciais antigas

2. **Investigue:**
   - Verifique logs de acesso
   - Monitore atividades suspeitas
   - Documente o incidente

3. **Previna:**
   - Revise processos de deploy
   - Implemente verificações automáticas
   - Treine a equipe sobre segurança

## 📞 Contato

Para questões de segurança, entre em contato com o administrador do sistema.

---

**Lembre-se:** Segurança é responsabilidade de todos! 🛡️
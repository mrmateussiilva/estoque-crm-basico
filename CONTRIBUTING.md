# Guia de Contribuição

Obrigado por considerar contribuir com o CRM Django! 🎉

## Como Contribuir

### Reportar Bugs

Se você encontrou um bug, por favor abra uma issue incluindo:
- Descrição clara do problema
- Passos para reproduzir
- Comportamento esperado vs. atual
- Screenshots (se aplicável)
- Ambiente (OS, Python version, Docker version)

### Sugerir Funcionalidades

Para sugerir novas funcionalidades:
1. Verifique se já não existe uma issue similar
2. Descreva claramente a funcionalidade
3. Explique o caso de uso
4. Se possível, sugira a implementação

### Desenvolvimento

#### Setup

```bash
# Clone o projeto
git clone <repo-url>
cd estoque_python

# Configure ambiente
docker-compose up -d --build
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py seed_data
```

#### Padrões de Código

- Siga PEP 8
- Use Black para formatação: `black .`
- Verifique com Flake8: `flake8 .`
- Máximo 120 caracteres por linha
- Docstrings em português
- Type hints quando possível

#### Testes

- Escreva testes para novas funcionalidades
- Mantenha cobertura > 80%
- Execute testes: `docker-compose exec web pytest`
- Testes devem passar antes do commit

#### Commits

Use commits semânticos:
```
feat: adiciona exportação de relatórios em PDF
fix: corrige cálculo de estoque negativo
docs: atualiza README com novos endpoints
test: adiciona testes para módulo de faturas
refactor: reorganiza views de produtos
style: formata código com black
```

#### Pull Requests

1. Fork o projeto
2. Crie uma branch: `git checkout -b feature/nova-funcionalidade`
3. Commit suas mudanças: `git commit -m 'feat: adiciona nova funcionalidade'`
4. Push para branch: `git push origin feature/nova-funcionalidade`
5. Abra um Pull Request

**Checklist do PR:**
- [ ] Código segue padrões do projeto
- [ ] Testes escritos e passando
- [ ] Documentação atualizada
- [ ] Sem conflitos com main
- [ ] Descrição clara das mudanças

## Estrutura do Projeto

```
accounts/     - Autenticação
customers/    - Clientes
suppliers/    - Fornecedores
products/     - Produtos
inventory/    - Estoque
sales/        - Vendas
invoices/     - Faturas
reports/      - Relatórios
api/          - API REST
```

## Prioridades

1. **Alta:** Bugs críticos, segurança
2. **Média:** Novas funcionalidades, melhorias
3. **Baixa:** Refatorações, otimizações

## Dúvidas?

Abra uma issue com a tag `question` ou entre em contato.

---

Obrigado pela contribuição! 🚀



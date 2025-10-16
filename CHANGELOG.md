# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

## [1.0.0] - 2024-01-15

### ✨ Funcionalidades Iniciais

#### Autenticação e Usuários
- Sistema de autenticação com login/logout
- 4 perfis de usuário (admin, manager, seller, warehouse)
- Controle de permissões por role
- Modelo de usuário customizado com campos extras

#### Módulo de Clientes
- CRUD completo de clientes
- Busca e filtros
- Histórico de pedidos
- Validação de CPF/CNPJ

#### Módulo de Fornecedores
- Cadastro de fornecedores
- Vinculação com produtos
- Informações de contato completas

#### Módulo de Produtos
- CRUD de produtos com SKU único
- Categorização
- Preços (custo e venda)
- Cálculo automático de margem de lucro
- Dimensões e peso
- Upload de fotos
- Código de barras

#### Módulo de Estoque
- Controle de quantidade em tempo real
- Localização no armazém
- Ajustes manuais com histórico
- Movimentações rastreadas (IN, OUT, ADJUSTMENT, RETURN)
- Alertas automáticos de estoque baixo
- Threshold configurável

#### Módulo de Vendas
- Criação de pedidos com múltiplos itens
- Fluxo completo: DRAFT → CONFIRMED → SHIPPED → DELIVERED
- Confirmação automática reduz estoque
- Cancelamento devolve ao estoque
- Descontos por pedido
- Cálculo automático de totais

#### Módulo de Faturas
- Geração automática a partir de pedidos
- Múltiplos métodos de pagamento
- Pagamentos parciais
- Controle de vencimento
- Auto-marcação como paga

#### Dashboard e Relatórios
- Dashboard principal com KPIs
- Vendas totais (últimos 30 dias)
- Pedidos pendentes
- Top 5 produtos
- Top 5 clientes
- Alertas de estoque
- Últimos pedidos
- Relatório de estoque atual
- Relatório de estoque baixo

#### API REST
- API completa com DRF
- Autenticação por Token
- Endpoints para todos os recursos
- Filtros e busca
- Paginação automática
- Ações customizadas (confirm, cancel, adjust)

#### Frontend
- Layout responsivo com Bootstrap 4
- Templates organizados por app
- Sidebar com navegação
- Cards de estatísticas
- Tabelas paginadas
- Formulários com validação
- Mensagens de feedback
- Ícones Font Awesome

#### DevOps
- Docker e Docker Compose
- Dockerfile otimizado
- Configuração de ambiente (.env)
- Makefile com comandos úteis
- Gunicorn para produção
- WhiteNoise para arquivos estáticos

#### Qualidade
- 24+ testes unitários
- Cobertura de código
- Configuração Flake8
- Black para formatação
- Pre-commit hooks
- pytest e pytest-django

#### Ferramentas
- Management command `seed_data`
- Faker para dados de teste
- Scripts de backup
- Logs estruturados

### 📝 Documentação
- README completo
- SUMMARY com guia rápido
- Exemplos de requisições API
- Instruções de instalação
- Credenciais de teste
- Estrutura do projeto

### 🐛 Correções
- N/A (versão inicial)

### 🔒 Segurança
- Validações server-side
- Proteção CSRF
- Autenticação obrigatória
- Permissões por role
- SQL Injection protegido (Django ORM)
- XSS protegido (templates escapados)

---

## Versões Futuras (Planejado)

### [1.1.0] - A definir
- [ ] Webhooks para integração externa
- [ ] Exportação de relatórios em PDF
- [ ] Gráficos interativos no dashboard
- [ ] Real-time com Django Channels
- [ ] Notificações por email
- [ ] Multi-tenancy (múltiplas empresas)
- [ ] API GraphQL

### [1.2.0] - A definir
- [ ] App mobile (React Native)
- [ ] Integração com ERPs
- [ ] Nota Fiscal Eletrônica
- [ ] Integração com transportadoras
- [ ] Controle de comissões
- [ ] Metas de vendas

---

**Formato:** [Versão] - Data
**Categorias:** ✨ Funcionalidades | 🐛 Correções | 🔒 Segurança | 📝 Documentação | ⚡ Performance



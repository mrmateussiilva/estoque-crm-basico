# CRM Django Bootstrap4 - Guia Rápido

## 🚀 Como Rodar o Projeto

### Opção 1: Docker (Recomendado)

```bash
# 1. Clone e entre no diretório
cd estoque_python

# 2. Copie as variáveis de ambiente
cp .env.example .env

# 3. Inicie os containers
docker-compose up -d --build

# 4. Execute as migrações
docker-compose exec web python manage.py migrate

# 5. Popule o banco com dados de exemplo
docker-compose exec web python manage.py seed_data

# 6. Acesse o sistema
# Web: http://localhost:8000
# Admin: http://localhost:8000/admin/
```

### Opção 2: Local (Desenvolvimento)

```bash
# 1. Crie e ative ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# 2. Instale dependências
pip install -r requirements.txt

# 3. Configure .env para SQLite
# DB_ENGINE=django.db.backends.sqlite3
# DB_NAME=db.sqlite3

# 4. Execute migrations e seed
python manage.py migrate
python manage.py seed_data

# 5. Inicie o servidor
python manage.py runserver

# 6. Acesse: http://localhost:8000
```

## 🔑 Credenciais de Acesso

| Usuário    | Senha        | Perfil      |
|-----------|--------------|-------------|
| admin     | admin123     | Admin       |
| manager   | manager123   | Gerente     |
| seller    | seller123    | Vendedor    |
| warehouse | warehouse123 | Estoquista  |

## 📋 Estrutura de Aplicações

```
accounts/     → Autenticação e usuários customizados
customers/    → Gerenciamento de clientes
suppliers/    → Gerenciamento de fornecedores
products/     → Produtos e categorias
inventory/    → Controle de estoque e movimentações
sales/        → Pedidos e vendas
invoices/     → Faturas e pagamentos
reports/      → Dashboard e relatórios
api/          → API REST (DRF)
```

## 🌐 Endpoints Principais (Web)

| URL                          | Descrição                    |
|------------------------------|------------------------------|
| `/`                          | Redireciona para dashboard   |
| `/accounts/login/`           | Login                        |
| `/dashboard/`                | Dashboard principal          |
| `/customers/`                | Lista de clientes            |
| `/suppliers/`                | Lista de fornecedores        |
| `/products/`                 | Lista de produtos            |
| `/inventory/`                | Controle de estoque          |
| `/sales/`                    | Pedidos de venda             |
| `/invoices/`                 | Faturas                      |
| `/admin/`                    | Painel administrativo Django |

## 🔌 API REST Endpoints

**Base URL:** `http://localhost:8000/api/`

### Autenticação

```bash
# Obter token
curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "seller", "password": "seller123"}'

# Resposta:
# {"token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"}

# Usar em requisições:
# Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

### Principais Endpoints

```
GET    /api/users/                    → Lista usuários
GET    /api/customers/                → Lista clientes
POST   /api/customers/                → Cria cliente
GET    /api/suppliers/                → Lista fornecedores
GET    /api/products/                 → Lista produtos
GET    /api/products/low_stock/       → Produtos com estoque baixo
GET    /api/inventory/                → Lista estoque
POST   /api/inventory/{id}/adjust/    → Ajusta estoque
GET    /api/stock-movements/          → Lista movimentações
GET    /api/orders/                   → Lista pedidos
POST   /api/orders/                   → Cria pedido
POST   /api/orders/{id}/confirm/      → Confirma pedido
POST   /api/orders/{id}/cancel/       → Cancela pedido
GET    /api/invoices/                 → Lista faturas
POST   /api/invoices/{id}/add_payment/ → Adiciona pagamento
```

## 📝 Exemplo de Requisições API

### 1. Autenticar e obter token

```bash
curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "seller",
    "password": "seller123"
  }'
```

### 2. Criar Cliente

```bash
curl -X POST http://localhost:8000/api/customers/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "João Silva",
    "email": "joao@example.com",
    "phone": "11999999999",
    "city": "São Paulo",
    "state": "SP",
    "is_active": true
  }'
```

### 3. Criar Pedido

```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "customer": 1,
    "discount": 0,
    "notes": "Pedido de teste",
    "items": [
      {
        "product": 1,
        "quantity": 2,
        "unit_price": 100.00
      },
      {
        "product": 2,
        "quantity": 1,
        "unit_price": 50.00
      }
    ]
  }'
```

### 4. Confirmar Pedido (reduz estoque)

```bash
curl -X POST http://localhost:8000/api/orders/1/confirm/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

### 5. Ajustar Estoque Manualmente

```bash
curl -X POST http://localhost:8000/api/inventory/1/adjust/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "quantity": 50,
    "type": "IN",
    "reference": "Compra NF-12345"
  }'
```

### 6. Listar Produtos com Estoque Baixo

```bash
curl -X GET http://localhost:8000/api/products/low_stock/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

## 🛠️ Comandos Úteis

### Docker

```bash
# Iniciar
docker-compose up -d

# Parar
docker-compose down

# Logs
docker-compose logs -f web

# Migrations
docker-compose exec web python manage.py migrate

# Shell Django
docker-compose exec web python manage.py shell

# Testes
docker-compose exec web pytest

# Popular banco novamente
docker-compose exec web python manage.py seed_data
```

### Makefile (Docker)

```bash
make up          # Inicia containers
make down        # Para containers
make migrate     # Aplica migrations
make seed        # Popula banco
make test        # Roda testes
make shell       # Shell Django
make logs        # Ver logs
```

## 📊 Fluxo Completo de Venda

1. **Criar Pedido** (status: DRAFT)
   - Adicionar itens ao pedido
   - Calcular total automaticamente

2. **Confirmar Pedido** (status: CONFIRMED)
   - Reduz estoque automaticamente
   - Valida disponibilidade de estoque
   - Registra movimentação

3. **Gerar Fatura** (a partir do pedido)
   - Fatura com status PENDING
   - Total igual ao pedido

4. **Registrar Pagamentos**
   - Múltiplos pagamentos (parciais ou total)
   - Auto-marca fatura como PAID quando quitada

5. **Atualizar Status do Pedido**
   - SHIPPED (enviado)
   - DELIVERED (entregue)

## 🎯 Funcionalidades Principais

### Dashboard
- Total de vendas (últimos 30 dias)
- Pedidos pendentes
- Produtos com estoque baixo
- Top 5 produtos mais vendidos
- Top 5 clientes
- Últimos pedidos
- Alertas de estoque

### Gestão de Estoque
- Controle de quantidade
- Localização no armazém
- Ajustes manuais (entrada, saída, ajuste, devolução)
- Histórico completo de movimentações
- Alertas automáticos (threshold: 10 unidades)

### Controle de Vendas
- Criação de pedidos com múltiplos itens
- Confirmação automática com redução de estoque
- Cancelamento com devolução ao estoque
- Descontos por pedido
- Status tracking completo

### Sistema de Faturas
- Geração automática a partir de pedidos
- Múltiplos métodos de pagamento
- Pagamentos parciais
- Controle de vencimento
- Status automático

## 🧪 Testes

```bash
# Rodar todos os testes
docker-compose exec web pytest

# Com cobertura
docker-compose exec web pytest --cov=.

# Teste específico
docker-compose exec web pytest sales/tests.py -v
```

**Testes Implementados:**
- ✅ Autenticação e permissões (4 testes)
- ✅ Produtos e cálculos (4 testes)
- ✅ Estoque e movimentações (4 testes)
- ✅ Fluxo de vendas completo (5 testes)
- ✅ Faturas e pagamentos (4 testes)
- ✅ Clientes e fornecedores (3 testes)

**Total: 24+ testes unitários**

## 📦 Tecnologias

- **Backend:** Python 3.10, Django 4.2
- **API:** Django REST Framework 3.14
- **BD:** PostgreSQL 15 / SQLite (dev)
- **Frontend:** Bootstrap 4.6, Font Awesome 5
- **Cache:** Redis, Celery
- **Testes:** Pytest, Coverage
- **Deploy:** Docker, Docker Compose

## 🔐 Permissões por Role

| Ação                    | Admin | Manager | Seller | Warehouse |
|-------------------------|-------|---------|--------|-----------|
| Ver Dashboard           | ✅    | ✅      | ✅     | ✅        |
| Criar Pedido            | ✅    | ✅      | ✅     | ❌        |
| Confirmar Pedido        | ✅    | ✅      | ❌     | ❌        |
| Ajustar Estoque         | ✅    | ✅      | ❌     | ✅        |
| Criar Fatura            | ✅    | ✅      | ❌     | ❌        |
| Gerenciar Usuários      | ✅    | ❌      | ❌     | ❌        |
| Acessar Admin Django    | ✅    | ✅      | ❌     | ❌        |

## 📧 Suporte

- **Logs:** `docker-compose logs -f web`
- **Migrations:** `docker-compose exec web python manage.py migrate`
- **Reset DB:** `docker-compose down -v && docker-compose up -d`
- **Recarregar dados:** `docker-compose exec web python manage.py seed_data`

---

**Sistema CRM Django v1.0** | Desenvolvido com ❤️ usando Django + Bootstrap 4



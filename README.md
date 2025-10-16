# CRM Django Bootstrap4

Sistema CRM completo desenvolvido com Django 4.x, Django REST Framework e Bootstrap 4. Inclui gerenciamento de clientes, fornecedores, produtos, estoque, vendas, faturas e relatórios.

## 🚀 Funcionalidades

### Autenticação e Autorização
- Sistema de login/logout com sessões Django
- 4 perfis de usuário com permissões específicas:
  - **Admin**: acesso total ao sistema
  - **Manager**: gerencia pedidos, aprova transações
  - **Seller**: cria e gerencia pedidos de venda
  - **Warehouse**: controla estoque e movimentações

### Módulos Principais

#### 👥 Clientes
- CRUD completo de clientes
- Histórico de pedidos por cliente
- Busca por nome, email, telefone ou documento
- Exportação de dados

#### 🚚 Fornecedores
- Cadastro de fornecedores
- Vinculação com produtos
- Informações de contato e endereço

#### 📦 Produtos
- Cadastro completo com SKU, preços, dimensões
- Categorização de produtos
- Controle de margem de lucro
- Upload de fotos
- Código de barras

#### 🏪 Estoque (Inventory)
- Controle de quantidade em estoque
- Localização de produtos no armazém
- Ajustes manuais com histórico
- Alertas de estoque baixo (threshold configurável)
- Movimentações rastreadas (entrada, saída, ajuste, devolução)

#### 🛒 Vendas
- Criação de pedidos com múltiplos itens
- Fluxo: Rascunho → Confirmado → Enviado → Entregue
- Confirmação automática reduz estoque
- Cancelamento devolve produtos ao estoque
- Descontos por pedido

#### 💰 Faturas e Pagamentos
- Geração automática de faturas a partir de pedidos
- Múltiplos métodos de pagamento (dinheiro, cartão, PIX, boleto, etc.)
- Controle de parcelas e pagamentos parciais
- Status: Pendente, Pago, Vencido, Cancelado

#### 📊 Dashboard e Relatórios
- KPIs: vendas totais, pedidos pendentes, estoque baixo
- Top 5 produtos mais vendidos
- Top 5 clientes
- Relatório de estoque atual
- Relatório de produtos com estoque baixo
- Alertas em tempo real

### API REST

API completa com Django REST Framework:
- Autenticação por Token
- Endpoints para todos os recursos
- Filtros, busca e ordenação
- Paginação automática
- Documentação interativa

## 📋 Pré-requisitos

- Docker e Docker Compose (recomendado)
- **OU** Python 3.10+ e PostgreSQL 13+ (para desenvolvimento local)

## 🐳 Instalação com Docker (Recomendado)

### 1. Clone o repositório

```bash
git clone <repository-url>
cd estoque_python
```

### 2. Configure as variáveis de ambiente

```bash
cp .env.example .env
# Edite o arquivo .env com suas configurações
# O arquivo .env.example contém todas as variáveis necessárias
```

### 3. Construa e inicie os containers

```bash
docker-compose up -d --build
```

### 4. Execute as migrações

```bash
docker-compose exec web python manage.py migrate
```

### 5. Popule o banco com dados de exemplo

```bash
docker-compose exec web python manage.py seed_data
```

### 6. Acesse o sistema

- **Web:** http://localhost:8000
- **Admin:** http://localhost:8000/admin/

### Credenciais de Acesso

| Usuário    | Senha        | Perfil      |
|-----------|--------------|-------------|
| admin     | admin123     | Admin       |
| manager   | manager123   | Gerente     |
| seller    | seller123    | Vendedor    |
| warehouse | warehouse123 | Estoquista  |

## 💻 Instalação Local (sem Docker)

### 1. Clone e configure ambiente virtual

```bash
git clone <repository-url>
cd estoque_python
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure o banco de dados

Edite `.env` para usar SQLite (desenvolvimento):

```env
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
```

### 4. Execute migrações e seed

```bash
python manage.py migrate
python manage.py seed_data
python manage.py createsuperuser  # Opcional
```

### 5. Inicie o servidor

```bash
python manage.py runserver
```

Acesse: http://localhost:8000

## 🛠️ Comandos Úteis

### Com Docker

```bash
# Iniciar containers
docker-compose up -d

# Parar containers
docker-compose down

# Ver logs
docker-compose logs -f web

# Executar migrations
docker-compose exec web python manage.py migrate

# Criar superusuário
docker-compose exec web python manage.py createsuperuser

# Popular banco de dados
docker-compose exec web python manage.py seed_data

# Executar testes
docker-compose exec web pytest

# Executar shell Django
docker-compose exec web python manage.py shell

# Coletar arquivos estáticos
docker-compose exec web python manage.py collectstatic --noinput
```

### Usando Makefile

```bash
make build       # Construir imagens
make up          # Iniciar containers
make down        # Parar containers
make migrate     # Aplicar migrações
make seed        # Popular banco
make test        # Executar testes
make shell       # Shell Django
make logs        # Ver logs
make lint        # Executar flake8
```

### Sem Docker

```bash
python manage.py runserver
python manage.py migrate
python manage.py seed_data
pytest
flake8 .
```

## 🔌 Endpoints da API

Base URL: `http://localhost:8000/api/`

### Autenticação

```bash
# Obter token de autenticação
POST /api/auth/token/
{
  "username": "seller",
  "password": "seller123"
}

# Resposta:
{
  "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
}

# Usar token nas requisições:
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

### Principais Endpoints

| Recurso           | Endpoint                  | Métodos          |
|-------------------|---------------------------|------------------|
| Usuários          | `/api/users/`             | GET              |
| Clientes          | `/api/customers/`         | GET, POST, PUT, DELETE |
| Fornecedores      | `/api/suppliers/`         | GET, POST, PUT, DELETE |
| Categorias        | `/api/categories/`        | GET, POST, PUT, DELETE |
| Produtos          | `/api/products/`          | GET, POST, PUT, DELETE |
| Produtos (baixo estoque) | `/api/products/low_stock/` | GET |
| Estoque           | `/api/inventory/`         | GET, PUT         |
| Ajustar Estoque   | `/api/inventory/{id}/adjust/` | POST        |
| Movimentações     | `/api/stock-movements/`   | GET              |
| Pedidos           | `/api/orders/`            | GET, POST, PUT   |
| Confirmar Pedido  | `/api/orders/{id}/confirm/` | POST           |
| Cancelar Pedido   | `/api/orders/{id}/cancel/` | POST            |
| Faturas           | `/api/invoices/`          | GET, POST        |
| Adicionar Pagamento | `/api/invoices/{id}/add_payment/` | POST   |
| Pagamentos        | `/api/payments/`          | GET, POST        |

### Exemplos de Requisições

#### Criar Cliente

```bash
curl -X POST http://localhost:8000/api/customers/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "João Silva",
    "email": "joao@example.com",
    "phone": "11999999999",
    "address": "Rua Teste, 123",
    "city": "São Paulo",
    "state": "SP",
    "is_active": true
  }'
```

#### Criar Pedido

```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "customer": 1,
    "discount": 0,
    "notes": "Pedido teste",
    "items": [
      {
        "product": 1,
        "quantity": 2,
        "unit_price": 100.00
      }
    ]
  }'
```

#### Ajustar Estoque

```bash
curl -X POST http://localhost:8000/api/inventory/1/adjust/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "quantity": 10,
    "type": "IN",
    "reference": "Compra NF-12345"
  }'
```

#### Listar Produtos com Estoque Baixo

```bash
curl -X GET http://localhost:8000/api/products/low_stock/ \
  -H "Authorization: Token YOUR_TOKEN"
```

## 🧪 Testes

O projeto inclui testes unitários para os principais modelos e fluxos.

```bash
# Com Docker
docker-compose exec web pytest

# Sem Docker
pytest

# Com cobertura
pytest --cov=. --cov-report=html
```

**Testes Implementados:**
- Modelos de usuário e permissões
- Cálculos de produtos (margem de lucro, etc.)
- Ajustes de estoque e movimentações
- Fluxo completo de pedidos (criação, confirmação, cancelamento)
- Faturas e pagamentos
- Total: 15+ testes unitários

## 📁 Estrutura do Projeto

```
estoque_python/
├── accounts/           # Autenticação e usuários customizados
├── customers/          # Gerenciamento de clientes
├── suppliers/          # Gerenciamento de fornecedores
├── products/           # Produtos e categorias
├── inventory/          # Controle de estoque
├── sales/              # Pedidos e vendas
├── invoices/           # Faturas e pagamentos
├── reports/            # Dashboard e relatórios
├── api/                # API REST (DRF)
├── crm_django/         # Configurações principais
├── templates/          # Templates HTML (Bootstrap 4)
├── static/             # Arquivos estáticos
├── media/              # Upload de arquivos
├── manage.py
├── requirements.txt
├── docker-compose.yml
├── Dockerfile
├── Makefile
└── README.md
```

## 🎨 Tecnologias Utilizadas

- **Backend:** Python 3.10, Django 4.2
- **API:** Django REST Framework 3.14
- **Banco de Dados:** PostgreSQL 15 / SQLite (dev)
- **Frontend:** Bootstrap 4.6, Font Awesome 5
- **Cache/Queue:** Redis, Celery
- **Testes:** Pytest, Coverage
- **Containerização:** Docker, Docker Compose
- **Linting:** Flake8, Black
- **Outros:** Pillow, Faker, xhtml2pdf

## 📊 Banco de Dados

### Principais Modelos

- **User**: Usuários com roles customizados
- **Customer**: Clientes
- **Supplier**: Fornecedores
- **Product**: Produtos com SKU, preços, dimensões
- **Category**: Categorias de produtos
- **Inventory**: Estoque atual por produto
- **StockMovement**: Histórico de movimentações
- **Order**: Pedidos de venda
- **OrderItem**: Itens do pedido
- **Invoice**: Faturas geradas
- **Payment**: Pagamentos recebidos
- **StockAlert**: Alertas de estoque baixo

## 🔒 Segurança

- Autenticação obrigatória para todas as views
- Controle de permissões por role
- Proteção CSRF habilitada
- Senhas hasheadas com PBKDF2
- Validações server-side em todos os formulários
- SQL Injection protegido pelo Django ORM
- XSS protegido por templates escapados

## 🚀 Produção

Para deploy em produção:

1. Defina `DEBUG=False` no `.env`
2. Configure `ALLOWED_HOSTS` corretamente
3. Use um servidor WSGI (Gunicorn, uWSGI)
4. Configure HTTPS (Nginx, Caddy)
5. Use banco de dados robusto (PostgreSQL)
6. Configure backups automáticos
7. Ative monitoramento e logs
8. Use SECRET_KEY forte e seguro

## 📝 Licença

Este projeto é fornecido como está, para fins educacionais e de demonstração.

## 👨‍💻 Desenvolvedor

Sistema desenvolvido como demonstração de um CRM completo com Django.

## 📞 Suporte

Para dúvidas ou problemas:
1. Verifique os logs: `docker-compose logs -f web`
2. Execute as migrations: `docker-compose exec web python manage.py migrate`
3. Recarregue os dados: `docker-compose exec web python manage.py seed_data`

---

**Versão:** 1.0.0  
**Django:** 4.2.7  
**Python:** 3.10+



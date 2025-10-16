# 🚀 Quick Start - CRM Django

## Iniciar em 5 minutos

### Com Docker (Recomendado)

```bash
# 1. Clone e entre no diretório
cd estoque_python

# 2. Copie variáveis de ambiente
cp .env.example .env

# 3. Suba os containers
docker-compose up -d --build

# 4. Execute migrations
docker-compose exec web python manage.py migrate

# 5. Popule o banco
docker-compose exec web python manage.py seed_data

# ✅ Pronto! Acesse: http://localhost:8000
# Login: seller / seller123
```

### Sem Docker

```bash
# 1. Ambiente virtual
python -m venv venv
source venv/bin/activate

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Configurar .env (SQLite)
echo "DB_ENGINE=django.db.backends.sqlite3" > .env
echo "DB_NAME=db.sqlite3" >> .env
echo "SECRET_KEY=dev-secret-key-change-in-production" >> .env

# 4. Migrations e seed
python manage.py migrate
python manage.py seed_data

# 5. Rodar
python manage.py runserver

# ✅ Pronto! Acesse: http://localhost:8000
```

## Credenciais

| Usuário   | Senha       |
|-----------|-------------|
| seller    | seller123   |
| admin     | admin123    |
| manager   | manager123  |
| warehouse | warehouse123|

## Testar API

```bash
# 1. Obter token
curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"seller","password":"seller123"}'

# 2. Listar produtos
curl http://localhost:8000/api/products/ \
  -H "Authorization: Token SEU_TOKEN_AQUI"
```

## Comandos Úteis

```bash
# Docker
docker-compose logs -f web    # Ver logs
docker-compose restart web    # Reiniciar
make seed                     # Repopular banco

# Local
python manage.py runserver    # Iniciar
pytest                        # Testes
```

## Estrutura

```
/dashboard/    → Dashboard principal
/customers/    → Clientes
/products/     → Produtos
/inventory/    → Estoque
/sales/        → Pedidos
/invoices/     → Faturas
/api/          → API REST
```

## Documentação Completa

- `README.md` - Documentação completa
- `SUMMARY.md` - Guia rápido com exemplos
- `CHANGELOG.md` - Histórico de versões

---

**Dúvidas?** Veja o `README.md` ou abra uma issue.



.PHONY: help build up down migrate shell seed test lint

help:
	@echo "Comandos disponíveis:"
	@echo "  make build    - Construir imagens Docker"
	@echo "  make up       - Iniciar containers"
	@echo "  make down     - Parar containers"
	@echo "  make migrate  - Aplicar migrações"
	@echo "  make shell    - Abrir shell Django"
	@echo "  make seed     - Popular banco com dados de exemplo"
	@echo "  make test     - Executar testes"
	@echo "  make lint     - Executar flake8"
	@echo "  make createsuperuser - Criar superusuário"

build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

migrate:
	docker-compose exec web python manage.py migrate

shell:
	docker-compose exec web python manage.py shell

seed:
	docker-compose exec web python manage.py seed_data

test:
	docker-compose exec web pytest

lint:
	docker-compose exec web flake8 .

createsuperuser:
	docker-compose exec web python manage.py createsuperuser

logs:
	docker-compose logs -f web

restart:
	docker-compose restart web



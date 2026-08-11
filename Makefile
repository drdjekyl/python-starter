# Les commandes du projet, à un seul endroit.
#
# Pourquoi un Makefile plutôt que des commandes dans le README : ici elles sont
# EXÉCUTABLES. Un README se périme en silence, un Makefile casse bruyamment.
# Et `make check` reproduit exactement ce que fait la CI — vous savez donc
# avant de pousser si ça va passer.

.DEFAULT_GOAL := help
.PHONY: help install lint format test check

help:  ## Affiche cette aide
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

install:  ## Crée l'environnement et installe tout (code + outils de dev)
	uv sync
	uv run pre-commit install

lint:  ## Vérifie le style et cherche les erreurs, sans rien modifier
	uv run ruff check .
	uv run ruff format --check .

format:  ## Corrige et reformate ce qui peut l'être automatiquement
	uv run ruff check --fix .
	uv run ruff format .

test:  ## Lance les tests avec la couverture
	uv run pytest --cov --cov-report=term-missing

check: lint test  ## Tout vérifier — exactement ce que fait la CI

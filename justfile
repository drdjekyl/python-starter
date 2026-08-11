# Les commandes du projet, à un seul endroit.
#
# Pourquoi `just` et pas `make` : `make` n'existe pas sous Windows. Git Bash ne
# le fournit pas, et l'obtenir suppose d'installer WSL2 — plusieurs étapes et un
# redémarrage avant la première ligne de Python. `just` s'installe en une
# commande, sur les trois systèmes, et n'a pas le piège des tabulations.
#
# Pourquoi un fichier de commandes plutôt que des commandes dans le README :
# ici elles sont EXÉCUTABLES. Un README se périme en silence, un fichier de
# recettes casse bruyamment. Et `just check` reproduit exactement ce que fait la
# CI — vous savez donc avant de pousser si ça va passer.
#
# Installation :  uv tool install rust-just
# La liste       :  just

# Sous Windows, `just` cherche `sh` par défaut, qui n'existe pas : sans cette
# ligne, chaque recette échoue avec « could not find sh ». Les recettes
# ci-dessous n'appellent que `uv`, elles se comportent donc de la même façon
# dans PowerShell et dans un shell POSIX.
set windows-shell := ["powershell.exe", "-NoLogo", "-Command"]

# `just` sans argument affiche la liste commentée des recettes.
default:
    @just --list

# Crée l'environnement et installe tout (code + outils de dev)
install:
    uv sync
    uv run pre-commit install

# Vérifie le style et cherche les erreurs, sans rien modifier
lint:
    uv run ruff check .
    uv run ruff format --check .

# Corrige et reformate ce qui peut l'être automatiquement
format:
    uv run ruff check --fix .
    uv run ruff format .

# Lance les tests avec la couverture
test:
    uv run pytest --cov --cov-report=term-missing

# Tout vérifier — exactement ce que fait la CI
check: lint test

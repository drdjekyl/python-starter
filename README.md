# python-starter

Le squelette de projet Python que je donne à mes stagiaires le premier jour :
`uv`, `ruff`, `pytest`, un `pyproject.toml` lisible, VS Code préconfiguré et
Claude Code déjà branché sur le projet.

Rien d'exotique, rien à désinstaller plus tard. Chaque choix est commenté
**dans le fichier concerné** — le dépôt s'explique tout seul, sans README de
300 lignes à maintenir à côté.

> Gabarit maintenu par [Python Rocks](https://pythonrocks.academy) — formation
> Python en entreprise. L'article qui détaille chaque décision :
> [Le setup que je donne à mes stagiaires le jour 1](https://pythonrocks.academy/ressources/).

## Démarrer

Un seul prérequis : [`uv`](https://docs.astral.sh/uv/). Il installe Python
lui-même, vous n'avez donc **pas** besoin d'un Python préexistant.

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Ensuite, depuis votre copie du gabarit :

```bash
make install   # crée le venv, installe tout, active les hooks de commit
make check     # lint + tests : doit passer au vert immédiatement
```

Si `make check` est vert, votre environnement est correct. C'est le seul
contrôle à faire avant de commencer à travailler.

## Ce que contient le gabarit

| Fichier | Rôle |
| --- | --- |
| `pyproject.toml` | Identité, dépendances et configuration de tous les outils, commenté ligne à ligne |
| `Makefile` | Les commandes du projet, exécutables — `make check` reproduit la CI à l'identique |
| `.pre-commit-config.yaml` | Lint automatique à chaque commit, sur les fichiers du commit seulement |
| `.github/workflows/ci.yml` | Les mêmes vérifications rejouées sur une machine neuve, en 3.12 et 3.13 |
| `.vscode/` | Interpréteur, format à la sauvegarde, panneau de tests — réglages partagés |
| `CLAUDE.md` | La mémoire de projet lue par Claude Code à chaque session |
| `.claude/commands/` | Deux commandes maison : `/verifier` et `/nouvelle-fonction` |
| `src/monprojet/` | Un module d'exemple, pour que les tests aient quelque chose à tester |

## L'adapter à votre projet

Quatre modifications, dans cet ordre :

1. **Renommer le paquet.** `src/monprojet/` → `src/votre_paquet/`, puis ajustez
   `packages` (`[tool.hatch.build.targets.wheel]`) et `source_pkgs`
   (`[tool.coverage.run]`) dans `pyproject.toml`. Ce sont les deux seules
   références au nom.
2. **Renseigner `[project]`** : `name`, `description`, `authors`.
3. **Supprimer l'exemple** : `src/monprojet/releves.py` et
   `tests/test_releves.py`, une fois que vous avez votre propre code.
4. **Réécrire `CLAUDE.md`** avec le périmètre et les conventions réels du
   projet.

Puis `uv add <paquet>` pour vos dépendances — jamais `pip install`, qui
contourne `uv.lock` et fait diverger votre environnement de celui de la CI.

## Les commandes

```bash
make help      # la liste, toujours à jour
make install   # environnement + hooks
make lint      # vérifie sans modifier
make format    # corrige et reformate
make test      # tests + couverture
make check     # lint + tests, ce que fait la CI
```

## Licence

MIT — reprenez-le, modifiez-le, utilisez-le en entreprise. Aucune attribution
requise.

# python-starter

Le squelette de projet Python que je donne à mes stagiaires le premier jour :
`uv`, `ruff`, `pytest`, un `pyproject.toml` lisible, VS Code préconfiguré et
Claude Code déjà branché sur le projet.

Rien d'exotique, rien à désinstaller plus tard. Chaque choix est commenté
**dans le fichier concerné** — le dépôt s'explique tout seul, sans README de
300 lignes à maintenir à côté.

Fonctionne à l'identique sous **Windows, macOS et Linux** : aucune commande de
ce dépôt ne dépend de `make`, de WSL ou d'un shell particulier.

> Gabarit maintenu par [Python Rocks](https://pythonrocks.academy) — formation
> Python en entreprise. L'article qui détaille chaque décision :
> [Le setup que je donne à mes stagiaires le jour 1](https://pythonrocks.academy/2026/08/11/setup-python-jour-1/).

## Prérequis

**1. VS Code** — [code.visualstudio.com](https://code.visualstudio.com/download).
Sous Windows, cochez « Ajouter à PATH » pendant l'installation. À la première
ouverture du dossier, VS Code proposera les extensions du projet
(`.vscode/extensions.json`) : acceptez.

**2. `uv`** — il installe Python lui-même, vous n'avez donc **pas** besoin d'un
Python préexistant.

```powershell
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**3. `just`**, le lanceur de commandes — installé par `uv`, donc rien de
nouveau à télécharger :

```bash
uv tool install rust-just
uv tool update-shell     # ajoute le dossier des outils au PATH
```

Vérifiez ensuite avec `uv --version` et `just --version`.

Si l'une des deux commandes reste introuvable, c'est que le PATH n'a pas été
rechargé. La règle qui explique tout : **un processus hérite du PATH de son
parent**. L'installateur met bien à jour la configuration du système, mais tout
terminal ouvert depuis un parent déjà lancé — VS Code, l'explorateur de
fichiers, un shell existant — reste aveugle à `uv`, y compris « fermé puis
rouvert ».

Il faut donc relancer le *parent*, pas seulement le terminal : quittez
entièrement VS Code et relancez-le depuis le menu Démarrer, le Dock ou le
lanceur d'applications. En cas de doute, une déconnexion/reconnexion de votre
session règle le problème à coup sûr.

*(Observé sous Windows 11 : le registre utilisateur contenait déjà le nouveau
chemin alors que les sessions filles ne le voyaient toujours pas.)*

## Démarrer

```bash
just install    # crée l'environnement, installe tout, active les hooks de commit
just check      # lint + tests : doit passer au vert immédiatement
```

Si `just check` est vert, votre environnement est correct. C'est le seul
contrôle à faire avant de commencer à travailler.

Ces commandes sont identiques dans PowerShell, dans le Terminal macOS et dans
un shell Linux.

## Les commandes

Elles sont déclarées dans le `justfile`, et la CI appelle exactement ces mêmes
recettes — il n'y a donc qu'une seule liste de commandes dans le projet, pas
deux à garder synchronisées.

```bash
just            # la liste commentée, toujours à jour
just install    # environnement + hooks
just lint       # vérifie sans modifier
just format     # corrige et reformate
just test       # tests + couverture
just check      # lint + tests, ce que fait la CI
```

> **Pourquoi pas un Makefile ?** Parce que `make` n'existe pas sous Windows :
> Git Bash ne le fournit pas, et l'obtenir suppose d'installer WSL2, soit
> plusieurs étapes et un redémarrage avant la première ligne de Python. `just`
> s'installe en une commande sur les trois systèmes, et n'a pas le piège des
> tabulations. Le `justfile` déclare `set windows-shell` : sans cette ligne,
> `just` chercherait `sh`, absent de Windows, et chaque recette échouerait.

## Ce que contient le gabarit

| Fichier | Rôle |
| --- | --- |
| `pyproject.toml` | Identité, dépendances et configuration des outils, commenté ligne à ligne |
| `justfile` | Les commandes du projet, exécutables — `just check` reproduit la CI à l'identique |
| `.pre-commit-config.yaml` | Lint automatique à chaque commit, sur les fichiers du commit seulement |
| `.github/workflows/ci.yml` | Les mêmes recettes rejouées sur une machine neuve, en 3.12 et 3.13 |
| `.github/dependabot.yml` | Une PR groupée par semaine pour les actions de la CI, épinglées par empreinte |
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

## Licence

MIT — reprenez-le, modifiez-le, utilisez-le en entreprise. Aucune attribution
requise.

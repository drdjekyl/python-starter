# Mon projet

Ce fichier est lu automatiquement par Claude Code à chaque session, dans ce dossier.
C'est la mémoire du projet : ce qu'un nouvel arrivant devrait savoir avant d'écrire
une ligne. Versionné, donc partagé par toute l'équipe.

Remplacez son contenu par celui de votre projet. Gardez-le court — **environ une
page**. Un fichier de 800 lignes n'est plus lu attentivement, ni par un humain ni
par un modèle : les règles importantes s'y noient. S'il grossit, c'est le signe
qu'il faut déplacer le détail ailleurs et n'en garder ici que la règle.

## Périmètre

Décrivez en deux phrases ce que fait ce projet, et surtout **ce qu'il ne fait pas**.
La deuxième partie est celle qui évite le plus de travail inutile.

## Conventions

- Python 3.12+, dépendances gérées avec `uv` (jamais `pip install` directement :
  cela contourne `uv.lock` et l'environnement diverge silencieusement).
- Lint et format avec `ruff`. Tests avec `pytest`.
- Le code vit dans `src/monprojet/`, les tests dans `tests/`.
- **Ne lancez pas `ruff` ni `pytest` à la main pour vérifier une modification** —
  le hook pre-commit lint à chaque commit et la CI joue la suite complète à chaque
  push. Une vérification manuelle en plus ne fait que consommer du temps.
- Toute fonction publique porte des annotations de type et une docstring qui dit
  *pourquoi*, pas *quoi* — le nom et la signature disent déjà *quoi*.
- Un cas d'erreur mérite son test. Une erreur non testée est une erreur qui ne
  marche pas.
- Préférez les diffs minimaux. Ne refactorez pas au passage ce que la tâche
  n'exigeait pas.

## Commandes

```bash
just install   # environnement + hooks
just check     # lint + tests, exactement ce que fait la CI
just format    # corriger automatiquement ce qui peut l'être
```

Les recettes sont dans le `justfile`, pas dans un Makefile : `make` n'existe pas
sous Windows. La CI appelle ces mêmes recettes par leur nom — il n'y a donc qu'une
seule liste de commandes dans le projet.

## Limites

Listez ici ce qui est interdit sans validation explicite : toucher à un schéma de
base de données, ajouter une dépendance, changer un contrat d'API public, déployer.
C'est la section qui vous évite les mauvaises surprises.

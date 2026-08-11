---
description: Ajoute une fonction et son test, aux conventions du projet
argument-hint: <description de la fonction>
---

Ajoute une fonction qui répond à ce besoin : **$ARGUMENTS**

Avant d'écrire quoi que ce soit, lis `src/monprojet/releves.py` et
`tests/test_releves.py` pour reprendre les conventions déjà en place.

Contraintes :

- Annotations de type sur la signature, docstring qui explique le *pourquoi* et
  les cas limites — pas une paraphrase du nom de la fonction.
- Fonction pure si c'est possible : pas d'effet de bord, pas d'état global.
- Une erreur explicite (`raise`) plutôt qu'une valeur de repli silencieuse.
- Un test par comportement, **y compris les cas d'erreur**. Utilise
  `pytest.mark.parametrize` dès qu'il y a plus de deux cas similaires.
- Exporte la fonction dans `src/monprojet/__init__.py` seulement si elle fait
  vraiment partie de l'API publique du paquet.

Montre-moi le diff avant de committer.

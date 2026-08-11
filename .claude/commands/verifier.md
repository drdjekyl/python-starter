---
description: Lance les vérifications du projet et explique les échecs
allowed-tools: Bash(just:*), Bash(uv run:*), Read, Edit
---

Lance `just check` puis analyse le résultat.

- Si tout passe : dis-le en une ligne, n'ajoute rien.
- Si quelque chose échoue : pour chaque échec, donne le fichier et la ligne, la
  cause réelle (pas juste le message d'erreur recopié), et le correctif proposé.
  Corrige uniquement ce que je te confirme.

Ne relance pas les vérifications une deuxième fois « pour être sûr ».

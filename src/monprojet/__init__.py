"""Mon projet — remplacez ce paquet par le vôtre.

Renommez le répertoire `src/monprojet/`, puis ajustez `packages` dans
`[tool.hatch.build.targets.wheel]` et `source_pkgs` dans `[tool.coverage.run]`
(fichier `pyproject.toml`). Ce sont les deux seuls endroits à changer.
"""

from monprojet.releves import Releve, celsius_vers_fahrenheit, moyenne, plus_chaud

__all__ = ["Releve", "celsius_vers_fahrenheit", "moyenne", "plus_chaud"]

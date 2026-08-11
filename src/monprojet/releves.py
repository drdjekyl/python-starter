"""Un module d'exemple : des relevés de température.

Il ne sert qu'à donner au gabarit du vrai code à tester. Ce qu'il illustre en
revanche est réutilisable partout : des annotations de type sur chaque
signature, des fonctions pures (mêmes entrées, mêmes sorties, aucun effet de
bord), et des erreurs explicites plutôt que des valeurs de repli silencieuses.
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass

# Zéro absolu en degrés Celsius. Une constante nommée vaut mieux qu'un -273.15
# recopié à trois endroits.
ZERO_ABSOLU_C = -273.15


@dataclass(frozen=True, slots=True)
class Releve:
    """Une mesure de température, horodatée et située.

    `frozen=True` interdit la modification après création : un relevé est un
    fait mesuré, pas un objet qu'on ajuste. `slots=True` évite le dictionnaire
    d'instance — utile dès qu'on en manipule des dizaines de milliers.
    """

    horodatage: dt.datetime
    station: str
    celsius: float

    def __post_init__(self) -> None:
        """Refuse une température physiquement impossible, dès la création.

        Valider ici plutôt qu'à l'usage garantit qu'un `Releve` qui existe est
        toujours valide — le reste du code n'a plus à s'en soucier.
        """
        if self.celsius < ZERO_ABSOLU_C:
            raise ValueError(
                f"{self.celsius} °C est sous le zéro absolu ({ZERO_ABSOLU_C} °C)"
            )


def celsius_vers_fahrenheit(celsius: float) -> float:
    """Convertit des degrés Celsius en degrés Fahrenheit."""
    return celsius * 9 / 5 + 32


def moyenne(releves: list[Releve]) -> float:
    """Température moyenne d'une série de relevés.

    Lève `ValueError` sur une liste vide : il n'existe pas de moyenne de rien.
    Renvoyer 0.0 serait plus « pratique » et introduirait un faux relevé à
    0 °C dans tous les calculs en aval.
    """
    if not releves:
        raise ValueError("Impossible de calculer la moyenne d'une série vide")
    return sum(r.celsius for r in releves) / len(releves)


def plus_chaud(releves: list[Releve]) -> Releve:
    """Le relevé le plus chaud de la série.

    En cas d'égalité, le premier rencontré l'emporte — c'est le comportement de
    `max`, et le test le fige explicitement pour qu'il ne change pas par
    accident.
    """
    if not releves:
        raise ValueError("Aucun relevé fourni")
    return max(releves, key=lambda r: r.celsius)

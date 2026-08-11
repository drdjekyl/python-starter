"""Tests du module d'exemple.

Ce qu'ils illustrent : une fixture pour les données partagées,
`pytest.mark.parametrize` pour couvrir plusieurs cas sans dupliquer le corps du
test, et `pytest.raises` pour vérifier qu'une erreur attendue est bien levée —
un cas d'erreur non testé est un cas d'erreur qui ne marche pas.
"""

import datetime as dt

import pytest

from monprojet.releves import (
    Releve,
    celsius_vers_fahrenheit,
    moyenne,
    plus_chaud,
)


@pytest.fixture
def serie() -> list[Releve]:
    """Trois relevés d'une même journée, volontairement dans le désordre."""
    jour = dt.datetime(2026, 8, 11, tzinfo=dt.UTC)
    return [
        Releve(jour.replace(hour=8), "Nice", 21.0),
        Releve(jour.replace(hour=14), "Nice", 29.0),
        Releve(jour.replace(hour=20), "Nice", 25.0),
    ]


@pytest.mark.parametrize(
    ("celsius", "attendu"),
    [
        (0.0, 32.0),  # point de congélation
        (100.0, 212.0),  # point d'ébullition
        (-40.0, -40.0),  # le point où les deux échelles se croisent
        (37.0, 98.6),  # température corporelle
    ],
)
def test_conversion_celsius_fahrenheit(celsius: float, attendu: float) -> None:
    assert celsius_vers_fahrenheit(celsius) == pytest.approx(attendu)


def test_moyenne(serie: list[Releve]) -> None:
    assert moyenne(serie) == pytest.approx(25.0)


def test_moyenne_refuse_une_serie_vide() -> None:
    with pytest.raises(ValueError, match="série vide"):
        moyenne([])


def test_plus_chaud(serie: list[Releve]) -> None:
    assert plus_chaud(serie).celsius == 29.0


def test_plus_chaud_refuse_une_serie_vide() -> None:
    with pytest.raises(ValueError, match="Aucun relevé"):
        plus_chaud([])


def test_plus_chaud_garde_le_premier_en_cas_degalite() -> None:
    """Fige le comportement de `max` : à égalité, le premier gagne."""
    jour = dt.datetime(2026, 8, 11, tzinfo=dt.UTC)
    premier = Releve(jour.replace(hour=10), "Nice", 30.0)
    second = Releve(jour.replace(hour=16), "Nice", 30.0)

    assert plus_chaud([premier, second]) is premier


def test_releve_refuse_une_temperature_sous_le_zero_absolu() -> None:
    with pytest.raises(ValueError, match="zéro absolu"):
        Releve(dt.datetime(2026, 8, 11, tzinfo=dt.UTC), "Nulle part", -300.0)


def test_releve_est_immuable(serie: list[Releve]) -> None:
    """`frozen=True` doit vraiment empêcher la modification."""
    with pytest.raises(AttributeError):
        serie[0].celsius = 99.0  # type: ignore[misc]

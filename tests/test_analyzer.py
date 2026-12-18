from decimal import Decimal

import pandas as pd
import pytest

from analyzer import analizuj_sprzedaz
from validator import sprawdz_dane


def _po_walidacji(surowe: pd.DataFrame) -> pd.DataFrame:
    """Zamienia surowe dane (stringi z CSV) na poprawne rekordy z typami."""
    return sprawdz_dane(surowe)["poprawne"]


def test_statystyki_ogolne(dane_sprzedazowe):
    wynik = analizuj_sprzedaz(_po_walidacji(dane_sprzedazowe))

    assert wynik["liczba_transakcji"] == 3
    assert wynik["sprzedane_sztuki"] == 6
    assert wynik["przychod"] == Decimal("900.00")


def test_grupowanie_wedlug_kategorii(dane_sprzedazowe):
    kategorie = analizuj_sprzedaz(_po_walidacji(dane_sprzedazowe))["wedlug_kategorii"]

    assert kategorie["kategoria"].tolist() == ["Elektronika", "Meble"]
    assert kategorie["sprzedane_sztuki"].tolist() == [3, 3]
    assert kategorie["przychod_zl"].tolist() == [Decimal("600"), Decimal("300")]


def test_produkty_posortowane_malejaco_po_przychodzie(dane_sprzedazowe):
    produkty = analizuj_sprzedaz(_po_walidacji(dane_sprzedazowe))["wedlug_produktow"]

    assert produkty["produkt"].tolist() == ["Monitor", "Krzesło", "Mysz"]
    assert produkty["przychod_zl"].tolist() == [
        Decimal("500"),
        Decimal("300"),
        Decimal("100"),
    ]
    assert list(produkty.columns) == ["produkt", "sprzedane_sztuki", "przychod_zl"]


def test_kwoty_bez_bledow_float(poprawne_dane):
    # 2 * 49.99 we float daje 99.97999999999999
    wynik = analizuj_sprzedaz(_po_walidacji(poprawne_dane))

    assert wynik["przychod"] == Decimal("99.98")


def test_nie_modyfikuje_danych_wejsciowych(dane_sprzedazowe):
    poprawne = _po_walidacji(dane_sprzedazowe)
    kolumny_przed = list(poprawne.columns)

    analizuj_sprzedaz(poprawne)

    assert list(poprawne.columns) == kolumny_przed


def test_puste_dane(dane_sprzedazowe):
    puste = _po_walidacji(dane_sprzedazowe.iloc[0:0])

    wynik = analizuj_sprzedaz(puste)

    assert wynik["liczba_transakcji"] == 0
    assert wynik["sprzedane_sztuki"] == 0
    assert wynik["przychod"] == Decimal("0")
    assert wynik["wedlug_kategorii"].empty
    assert wynik["wedlug_produktow"].empty


def test_brak_wymaganych_kolumn(poprawne_dane):
    with pytest.raises(ValueError, match="Brak kolumn"):
        analizuj_sprzedaz(poprawne_dane.drop(columns="kategoria"))

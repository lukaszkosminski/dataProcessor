import pandas as pd
import pytest


@pytest.fixture
def poprawny_rekord():

    return {
        "id_transakcji": "1",
        "data": "2026-01-15",
        "produkt": "Mysz",
        "kategoria": "Elektronika",
        "ilosc": "2",
        "cena_jednostkowa": "49.99",
    }


@pytest.fixture
def poprawne_dane(poprawny_rekord):

    return pd.DataFrame([poprawny_rekord])


@pytest.fixture
def dane_sprzedazowe():

    return pd.DataFrame(
        [
            {
                "id_transakcji": "1",
                "data": "2026-01-15",
                "produkt": "Mysz",
                "kategoria": "Elektronika",
                "ilosc": "2",
                "cena_jednostkowa": "50.00",
            },
            {
                "id_transakcji": "2",
                "data": "2026-01-16",
                "produkt": "Monitor",
                "kategoria": "Elektronika",
                "ilosc": "1",
                "cena_jednostkowa": "500.00",
            },
            {
                "id_transakcji": "3",
                "data": "2026-01-17",
                "produkt": "Krzesło",
                "kategoria": "Meble",
                "ilosc": "3",
                "cena_jednostkowa": "100.00",
            },
        ]
    )

from loader import lista_plikow


def test_lista_plikow(tmp_path):

    (tmp_path / "sprzedaz.csv").touch()

    wynik = lista_plikow(tmp_path)

    assert len(wynik) == 1

    assert wynik[0].name == "sprzedaz.csv"


def test_lista_plikow_pusty_katalog(tmp_path):

    wynik = lista_plikow(tmp_path)

    assert wynik == []

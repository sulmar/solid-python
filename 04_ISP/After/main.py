"""ISP – wariant AFTER: interfejs podzielony na IZapisRaportu i IOdczytRaportu."""
from abc import ABC, abstractmethod
from pathlib import Path

KATALOG = Path(__file__).resolve().parent


def fmt(wartosc: float) -> str:
    """Format jak w C# "0.###": 5.0 -> "5", 0.25 -> "0.25"."""
    return f"{wartosc:.3f}".rstrip("0").rstrip(".")


# Wąski interfejs: tylko zapis.
class IZapisRaportu(ABC):
    @abstractmethod
    def zapisz(self, raport: str) -> None: ...


# Wąski interfejs: tylko odczyt.
class IOdczytRaportu(ABC):
    @abstractmethod
    def odczytaj(self) -> str: ...


class ZapisDoPliku(IZapisRaportu, IOdczytRaportu):
    def __init__(self, sciezka: Path) -> None:
        self.sciezka = sciezka

    def zapisz(self, raport: str) -> None:
        self.sciezka.write_text(raport, encoding="utf-8")

    def odczytaj(self) -> str:
        return self.sciezka.read_text(encoding="utf-8")


class ZapisDoKonsoli(IZapisRaportu):
    def zapisz(self, raport: str) -> None:
        print(f"Raport: {raport}")


# Klient publikujący raport: zależy wyłącznie od możliwości zapisu.
class PublikatorRaportu:
    def __init__(self, zapis: IZapisRaportu) -> None:
        self.zapis = zapis

    def publikuj(self, tresc: str) -> None:
        self.zapis.zapisz(tresc)


def main() -> None:
    print("=== ISP (Interface Segregation Principle) | wariant AFTER ===")
    print("Opis: interfejs podzielony na IZapisRaportu i IOdczytRaportu. Klienci biorą tylko to, czego potrzebują.")
    print("Dane wejściowe: 2, 4, 6, 8")

    dane = [2, 4, 6, 8]
    raport = f"Średnia: {fmt(sum(dane) / len(dane))}, Rozstęp: {fmt(max(dane) - min(dane))}"
    print(f"Wynik: {raport}")

    # Klient publikujący raport potrzebuje wyłącznie zapisu.
    PublikatorRaportu(ZapisDoKonsoli()).publikuj(raport)

    # Plik implementuje oba interfejsy, więc może być użyty w obu rolach.
    plik = ZapisDoPliku(KATALOG / "raport.txt")
    PublikatorRaportu(plik).publikuj(raport)

    odczyt: IOdczytRaportu = plik
    print(f"Odczytano z pliku: {odczyt.odczytaj()}")

    # Konsola nie implementuje IOdczytRaportu - poniższy kod nie przejdzie sprawdzania typów (mypy):
    # odczyt_k: IOdczytRaportu = ZapisDoKonsoli()

    print("Konsekwencja: PublikatorRaportu zależy tylko od IZapisRaportu, więc nie zna metody Odczytaj.")
    print("ZapisDoKonsoli nie musi udawać odczytu, a zmiany w odczycie nie dotkną publikatora.")


if __name__ == "__main__":
    main()

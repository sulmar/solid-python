"""ISP – wariant BEFORE: gruby interfejs IRaport (Zapisz + Odczytaj)."""
import io
from abc import ABC, abstractmethod
from pathlib import Path

KATALOG = Path(__file__).resolve().parent


def fmt(wartosc: float) -> str:
    """Format jak w C# "0.###": 5.0 -> "5", 0.25 -> "0.25"."""
    return f"{wartosc:.3f}".rstrip("0").rstrip(".")


# Za gruby interfejs: zapis i odczyt w jednym kontrakcie.
class IRaport(ABC):
    @abstractmethod
    def zapisz(self, raport: str) -> None: ...

    @abstractmethod
    def odczytaj(self) -> str: ...


class ZapisDoPliku(IRaport):
    def __init__(self, sciezka: Path) -> None:
        self.sciezka = sciezka

    def zapisz(self, raport: str) -> None:
        self.sciezka.write_text(raport, encoding="utf-8")

    def odczytaj(self) -> str:
        return self.sciezka.read_text(encoding="utf-8")


class ZapisDoKonsoli(IRaport):
    def zapisz(self, raport: str) -> None:
        print(f"Raport: {raport}")

    # Wymuszona metoda, której konsola nie obsługuje.
    def odczytaj(self) -> str:
        raise io.UnsupportedOperation("Konsola nie obsługuje odczytu raportu.")


# Klient, który tylko publikuje raport, ale zależy od pełnego IRaport.
class PublikatorRaportu:
    def __init__(self, raport: IRaport) -> None:
        self.raport = raport

    def publikuj(self, tresc: str) -> None:
        self.raport.zapisz(tresc)


def main() -> None:
    print("=== ISP (Interface Segregation Principle) | wariant BEFORE ===")
    print("Opis: interfejs IRaport zawiera Zapisz i Odczytaj, więc ZapisDoKonsoli musi mieć obie metody.")
    print("Dane wejściowe: 2, 4, 6, 8")

    dane = [2, 4, 6, 8]
    raport = f"Średnia: {fmt(sum(dane) / len(dane))}, Rozstęp: {fmt(max(dane) - min(dane))}"
    print(f"Wynik: {raport}")

    # Klient publikujący raport: potrzebuje tylko zapisu.
    konsola = ZapisDoKonsoli()
    PublikatorRaportu(konsola).publikuj(raport)

    # Konsola nie potrafi odczytać raportu - metoda odczytaj rzuca wyjątek.
    try:
        print(konsola.odczytaj())
    except io.UnsupportedOperation as ex:
        print(f"Błąd: {ex}")

    plik = ZapisDoPliku(KATALOG / "raport.txt")
    PublikatorRaportu(plik).publikuj(raport)
    print(f"Odczytano z pliku: {plik.odczytaj()}")

    print("Konsekwencja: PublikatorRaportu widzi pełny IRaport, więc zależy od Odczytaj,")
    print("choć jej nigdy nie wywołuje. Klasa ZapisDoKonsoli musi udawać możliwość odczytu.")


if __name__ == "__main__":
    main()

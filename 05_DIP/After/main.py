"""DIP – wariant AFTER: Analiza zależy od abstrakcji IZapisRaportu, implementację dostaje z zewnątrz."""
from abc import ABC, abstractmethod
from pathlib import Path

KATALOG = Path(__file__).resolve().parent


def fmt(wartosc: float) -> str:
    """Format jak w C# "0.###": 5.0 -> "5", 0.25 -> "0.25"."""
    return f"{wartosc:.3f}".rstrip("0").rstrip(".")


# Abstrakcja: wysokopoziomowa logika zależy od tego interfejsu.
class IZapisRaportu(ABC):
    @abstractmethod
    def zapisz(self, raport: str) -> None: ...


# Logika analizy: nie wie, gdzie trafi raport.
class Analiza:
    def __init__(self, zapis: IZapisRaportu) -> None:
        self.zapis = zapis

    def wykonaj(self, dane: list[float]) -> str:
        posortowane = sorted(dane)
        mediana = (posortowane[(len(posortowane) - 1) // 2] + posortowane[len(posortowane) // 2]) / 2.0
        raport = (
            f"Średnia: {fmt(sum(dane) / len(dane))}, "
            f"Mediana: {fmt(mediana)}, "
            f"Rozstęp: {fmt(max(dane) - min(dane))}"
        )

        self.zapis.zapisz(raport)
        return raport


class ZapisDoPliku(IZapisRaportu):
    def __init__(self, sciezka: Path) -> None:
        self.sciezka = sciezka

    def zapisz(self, raport: str) -> None:
        self.sciezka.write_text(raport + "\n", encoding="utf-8")


class ZapisDoKonsoli(IZapisRaportu):
    def zapisz(self, raport: str) -> None:
        print(f"Raport: {raport}")


# Implementacja do testów: trzyma raport w pamięci.
class ZapisWPamieci(IZapisRaportu):
    def __init__(self) -> None:
        self.raport = ""

    def zapisz(self, raport: str) -> None:
        self.raport = raport


def main() -> None:
    print("=== DIP (Dependency Inversion Principle) | wariant AFTER ===")
    print("Opis: Analiza zależy od abstrakcji IZapisRaportu, a konkretną implementację dostaje z zewnątrz.")
    print("Dane wejściowe: 2, 4, 6, 8")
    print()

    dane = [2, 4, 6, 8]
    sciezka_raportu = KATALOG / "raport.txt"

    # Ta sama klasa Analiza z trzema różnymi implementacjami zapisu.
    print("--- 1. ZapisDoPliku ---")
    Analiza(ZapisDoPliku(sciezka_raportu)).wykonaj(dane)
    print(f"Plik: {sciezka_raportu}")
    print()

    print("--- 2. ZapisDoKonsoli ---")
    Analiza(ZapisDoKonsoli()).wykonaj(dane)
    print()

    print("--- 3. ZapisWPamieci (bez systemu plików) ---")
    pamiec = ZapisWPamieci()
    Analiza(pamiec).wykonaj(dane)
    print(f"Raport w pamięci: {pamiec.raport}")

    # Weryfikacja poprawności raportu bez dotykania dysku.
    oczekiwany = "Średnia: 5, Mediana: 5, Rozstęp: 6"
    print("Weryfikacja raportu: OK" if pamiec.raport == oczekiwany else "Weryfikacja raportu: BŁĄD")
    print()

    print("DIP: Analiza zależy od interfejsu IZapisRaportu, a nie od ZapisDoPliku.")
    print("DI (Dependency Injection): sposób dostarczenia zależności - tu przez konstruktor,")
    print("a wybór implementacji robi ręcznie main() (bez kontenera DI).")
    print("Konsekwencja: nowy sposób zapisu = nowa klasa IZapisRaportu, Analiza się nie zmienia.")


if __name__ == "__main__":
    main()

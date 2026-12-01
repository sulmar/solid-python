"""SRP – wariant AFTER: każda klasa ma jedną odpowiedzialność, main() tylko koordynuje."""
from pathlib import Path

KATALOG = Path(__file__).resolve().parent
SCIEZKA_POMIAROW = KATALOG.parents[1] / "00_Start" / "pomiary.txt"


def fmt(wartosc: float) -> str:
    """Format jak w C# "0.###": 5.0 -> "5", 0.25 -> "0.25"."""
    return f"{wartosc:.3f}".rstrip("0").rstrip(".")


# Odpowiedzialność: odczyt pomiarów z pliku.
class CzytnikPomiarow:
    def wczytaj(self, sciezka: Path) -> list[float]:
        return [
            float(linia)
            for linia in sciezka.read_text(encoding="utf-8").splitlines()
            if linia.strip()
        ]


# Odpowiedzialność: obliczenia statystyczne (nie zna plików).
class KalkulatorStatystyk:
    def srednia(self, dane: list[float]) -> float:
        return sum(dane) / len(dane)


# Odpowiedzialność: zapis tekstu do pliku.
class ZapisDoPliku:
    def zapisz(self, sciezka: Path, tresc: str) -> None:
        sciezka.write_text(tresc + "\n", encoding="utf-8")


def main() -> None:
    print("=== SRP (Single Responsibility Principle) | wariant AFTER ===")
    print("Opis: każda klasa ma jedną odpowiedzialność, main() tylko koordynuje ich pracę.")
    print("Dane wejściowe: pomiary.txt -> 2, 4, 6, 8")

    kalkulator = KalkulatorStatystyk()

    # Demonstracja: średnią można policzyć bez systemu plików.
    srednia_z_tablicy = kalkulator.srednia([2, 4, 6, 8])
    print(f"Średnia z tablicy w pamięci (bez pliku): {fmt(srednia_z_tablicy)}")

    # Koordynacja: main() łączy klasy, ale sam nie czyta, nie liczy i nie zapisuje.
    sciezka_raportu = KATALOG / "raport.txt"

    pomiary = CzytnikPomiarow().wczytaj(SCIEZKA_POMIAROW)
    srednia = kalkulator.srednia(pomiary)
    raport = f"Średnia: {fmt(srednia)}"

    ZapisDoPliku().zapisz(sciezka_raportu, raport)

    print(f"Wynik: {raport}")
    print(f"Zapisano raport do pliku: {sciezka_raportu}")
    print("Konsekwencja: zmiana formatu wejścia dotyczy tylko CzytnikPomiarow,")
    print("algorytmu - tylko KalkulatorStatystyk, a zapisu - tylko ZapisDoPliku.")


if __name__ == "__main__":
    main()

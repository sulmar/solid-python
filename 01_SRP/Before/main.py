"""SRP – wariant BEFORE: jedna klasa czyta dane, liczy wynik i zapisuje raport."""
from pathlib import Path

KATALOG = Path(__file__).resolve().parent
SCIEZKA_POMIAROW = KATALOG.parents[1] / "00_Start" / "pomiary.txt"


def fmt(wartosc: float) -> str:
    """Format jak w C# "0.###": 5.0 -> "5", 0.25 -> "0.25"."""
    return f"{wartosc:.3f}".rstrip("0").rstrip(".")


# Jedna klasa z trzema odpowiedzialnościami.
class AnalizaPomiarow:
    def uruchom(self, sciezka_pomiarow: Path, sciezka_raportu: Path) -> str:
        # Odpowiedzialność 1: odczyt danych (format: jedna liczba w wierszu).
        # Zmiana formatu (np. liczby oddzielone średnikiem) wymaga zmiany TEJ klasy.
        pomiary = [
            float(linia)
            for linia in sciezka_pomiarow.read_text(encoding="utf-8").splitlines()
            if linia.strip()
        ]

        # Odpowiedzialność 2: obliczenia (algorytm: średnia).
        # Zmiana algorytmu również wymaga zmiany TEJ klasy.
        srednia = sum(pomiary) / len(pomiary)
        raport = f"Średnia: {fmt(srednia)}"

        # Odpowiedzialność 3: zapis raportu do pliku.
        # Zmiana sposobu zapisu (np. JSON, baza danych) również wymaga zmiany TEJ klasy.
        sciezka_raportu.write_text(raport + "\n", encoding="utf-8")
        return raport


def main() -> None:
    print("=== SRP (Single Responsibility Principle) | wariant BEFORE ===")
    print("Opis: jedna klasa czyta dane, liczy wynik i zapisuje raport.")
    print("Dane wejściowe: pomiary.txt -> 2, 4, 6, 8")

    analiza = AnalizaPomiarow()
    raport = analiza.uruchom(SCIEZKA_POMIAROW, KATALOG / "raport.txt")

    print(f"Wynik: {raport}")
    print("Konsekwencja: zmiana formatu wejścia, algorytmu albo sposobu zapisu")
    print("wymaga edycji TEJ SAMEJ klasy AnalizaPomiarow (naruszenie SRP).")


if __name__ == "__main__":
    main()

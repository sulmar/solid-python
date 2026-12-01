"""Punkt wyjścia: prosty program bez interfejsów i dodatkowych klas."""
from pathlib import Path

KATALOG = Path(__file__).resolve().parent


def fmt(wartosc: float) -> str:
    """Format jak w C# "0.###": 5.0 -> "5", 0.25 -> "0.25"."""
    return f"{wartosc:.3f}".rstrip("0").rstrip(".")


def main() -> None:
    # 1. Wczytaj pomiary z pliku (jedna liczba w wierszu).
    sciezka_pomiarow = KATALOG / "pomiary.txt"
    pomiary = [
        float(linia)
        for linia in sciezka_pomiarow.read_text(encoding="utf-8").splitlines()
        if linia.strip()
    ]

    # 2. Oblicz średnią.
    srednia = sum(pomiary) / len(pomiary)

    # 3. Wyświetl wynik.
    raport = f"Średnia: {fmt(srednia)}"
    print(raport)

    # 4. Zapisz wynik do pliku.
    sciezka_raportu = KATALOG / "raport.txt"
    sciezka_raportu.write_text(raport + "\n", encoding="utf-8")
    print(f"Zapisano raport do pliku: {sciezka_raportu}")


if __name__ == "__main__":
    main()

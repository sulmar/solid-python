"""DIP – wariant BEFORE: klasa Analiza sama tworzy konkretną klasę ZapisDoPliku."""
from pathlib import Path

KATALOG = Path(__file__).resolve().parent


def fmt(wartosc: float) -> str:
    """Format jak w C# "0.###": 5.0 -> "5", 0.25 -> "0.25"."""
    return f"{wartosc:.3f}".rstrip("0").rstrip(".")


# Wysokopoziomowa logika zależy od niskopoziomowego szczegółu.
class Analiza:
    def wykonaj(self, dane: list[float]) -> str:
        posortowane = sorted(dane)
        mediana = (posortowane[(len(posortowane) - 1) // 2] + posortowane[len(posortowane) // 2]) / 2.0
        raport = (
            f"Średnia: {fmt(sum(dane) / len(dane))}, "
            f"Mediana: {fmt(mediana)}, "
            f"Rozstęp: {fmt(max(dane) - min(dane))}"
        )

        # Bezpośrednie tworzenie konkretnej klasy: Analiza zna mechanizm zapisu.
        zapis = ZapisDoPliku()
        zapis.zapisz(raport)
        return raport


class ZapisDoPliku:
    def zapisz(self, raport: str) -> None:
        (KATALOG / "raport.txt").write_text(raport + "\n", encoding="utf-8")


def main() -> None:
    print("=== DIP (Dependency Inversion Principle) | wariant BEFORE ===")
    print("Opis: klasa Analiza sama tworzy konkretną klasę ZapisDoPliku.")
    print("Dane wejściowe: 2, 4, 6, 8")

    raport = Analiza().wykonaj([2, 4, 6, 8])

    print(f"Wynik: {raport}")
    print(f"Zapisano do pliku: {KATALOG / 'raport.txt'}")
    print("Konsekwencja: zmiana sposobu zapisu (konsola, pamięć, inny format) wymaga edycji klasy Analiza.")


if __name__ == "__main__":
    main()

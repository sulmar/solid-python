"""OCP – wariant BEFORE: KalkulatorStatystyk wybiera algorytm instrukcją if/elif (jak switch)."""


def fmt(wartosc: float) -> str:
    """Format jak w C# "0.###": 5.0 -> "5", 0.25 -> "0.25"."""
    return f"{wartosc:.3f}".rstrip("0").rstrip(".")


class KalkulatorStatystyk:
    def oblicz(self, algorytm: str, dane: list[float]) -> float:
        # Każdy nowy algorytm wymaga dopisania kolejnego przypadku do TEJ metody.
        if algorytm == "srednia":
            return sum(dane) / len(dane)
        if algorytm == "rozstep":
            return max(dane) - min(dane)
        raise ValueError(f"Nieznany algorytm: {algorytm}")


def main() -> None:
    print("=== OCP (Open/Closed Principle) | wariant BEFORE ===")
    print("Opis: KalkulatorStatystyk wybiera algorytm instrukcją switch.")
    print("Dodanie nowego algorytmu wymaga modyfikacji istniejącej metody Oblicz.")
    print("Dane wejściowe: 2, 4, 6, 8")

    dane = [2, 4, 6, 8]
    kalkulator = KalkulatorStatystyk()

    for algorytm in ["srednia", "rozstep"]:
        print(f"Wynik ({algorytm}): {fmt(kalkulator.oblicz(algorytm, dane))}")

    # Próba użycia algorytmu, którego klasa jeszcze nie obsługuje.
    try:
        print(f"Wynik (mediana): {fmt(kalkulator.oblicz('mediana', dane))}")
    except ValueError as ex:
        print(f"Błąd: {ex}")

    print("Konsekwencja: aby dodać medianę, trzeba zmodyfikować metodę Oblicz (dopisać przypadek).")
    print("Sam if/elif nie jest błędem - problemem jest to, że nowy przypadek wymaga edycji istniejącego kodu.")


if __name__ == "__main__":
    main()

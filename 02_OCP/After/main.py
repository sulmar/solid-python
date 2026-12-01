"""OCP – wariant AFTER: każdy algorytm to osobna klasa IStatystyka."""
from abc import ABC, abstractmethod


def fmt(wartosc: float) -> str:
    """Format jak w C# "0.###": 5.0 -> "5", 0.25 -> "0.25"."""
    return f"{wartosc:.3f}".rstrip("0").rstrip(".")


# Kontrakt algorytmu statystycznego.
class IStatystyka(ABC):
    nazwa: str

    @abstractmethod
    def oblicz(self, dane: list[float]) -> float: ...


class Srednia(IStatystyka):
    nazwa = "srednia"

    def oblicz(self, dane: list[float]) -> float:
        return sum(dane) / len(dane)


class Rozstep(IStatystyka):
    nazwa = "rozstep"

    def oblicz(self, dane: list[float]) -> float:
        return max(dane) - min(dane)


# Nowy algorytm dodany bez zmiany powyższych klas.
class Mediana(IStatystyka):
    nazwa = "mediana"

    def oblicz(self, dane: list[float]) -> float:
        posortowane = sorted(dane)
        srodek = len(posortowane) // 2
        if len(posortowane) % 2 == 1:
            return posortowane[srodek]
        return (posortowane[srodek - 1] + posortowane[srodek]) / 2


# Kod wykonujący obliczenia: nie zna konkretnych algorytmów.
class KalkulatorStatystyk:
    def oblicz(self, algorytmy: list[IStatystyka], dane: list[float]) -> dict[str, float]:
        return {algorytm.nazwa: algorytm.oblicz(dane) for algorytm in algorytmy}


def main() -> None:
    print("=== OCP (Open/Closed Principle) | wariant AFTER ===")
    print("Opis: każdy algorytm to osobna klasa IStatystyka. Kalkulator działa na kolekcji interfejsów.")
    print("Dane wejściowe: 2, 4, 6, 8")

    dane = [2, 4, 6, 8]

    # Rejestracja algorytmów. Dodanie nowego algorytmu = nowa klasa + jedna linia tutaj.
    algorytmy: list[IStatystyka] = [
        Srednia(),
        Rozstep(),
        Mediana(),
    ]

    wyniki = KalkulatorStatystyk().oblicz(algorytmy, dane)
    for nazwa, wartosc in wyniki.items():
        print(f"Wynik ({nazwa}): {fmt(wartosc)}")

    print("Konsekwencja: mediana wymagała nowej klasy Mediana i wpisu do kolekcji.")
    print("Klasy Srednia, Rozstep ani KalkulatorStatystyk nie zostały zmienione.")


if __name__ == "__main__":
    main()

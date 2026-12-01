"""LSP – wariant AFTER: wszystkie implementacje INormalizacja przestrzegają tego samego kontraktu."""
import math
from abc import ABC, abstractmethod


def formatuj(tablica: list[float]) -> str:
    return ", ".join(f"{x:.3f}".rstrip("0").rstrip(".") for x in tablica)


# Sprawdza kontrakt INormalizacja. Rzuca wyjątek przy naruszeniu.
def sprawdz_kontrakt(normalizacja: "INormalizacja") -> None:
    wejscie = [2.0, 4.0, 6.0, 8.0]
    kopia_wejscia = list(wejscie)
    wynik = normalizacja.normalizuj(wejscie)

    if wejscie != kopia_wejscia:
        raise RuntimeError("dane wejściowe zostały zmodyfikowane.")
    if wynik is wejscie:
        raise RuntimeError("zwrócono tę samą tablicę zamiast nowej.")
    if len(wynik) != len(wejscie):
        raise RuntimeError("wynik ma inną długość niż wejście.")

    zera = [0.0, 0.0, 0.0]
    wynik_zer = normalizacja.normalizuj(zera)
    if any(math.isnan(x) for x in wynik_zer):
        raise RuntimeError("dla tablicy zerowej wynik zawiera NaN.")

    print("Kontrakt: OK")


# Kontrakt: przyjmuje niepustą listę liczb, zwraca NOWĄ listę tej samej długości,
# nie modyfikuje danych wejściowych i obsługuje listę samych zer.
class INormalizacja(ABC):
    @abstractmethod
    def normalizuj(self, dane: list[float]) -> list[float]: ...


# Poprawna implementacja: dzieli przez maksimum modułów, zwraca nową listę.
class NormalizacjaMaxAbs(INormalizacja):
    def normalizuj(self, dane: list[float]) -> list[float]:
        max_abs = max(abs(x) for x in dane)
        if max_abs == 0:
            return [0.0] * len(dane)
        return [x / max_abs for x in dane]


# Poprawiona wersja dawnej NormalizacjaWMiejscu: pracuje na KOPII, oryginał pozostaje nietknięty.
class NormalizacjaZKopia(INormalizacja):
    def normalizuj(self, dane: list[float]) -> list[float]:
        wynik = list(dane)
        maks = max(wynik)
        if maks == 0:
            return wynik  # same zera - kopia zawiera te same zera
        return [x / maks for x in wynik]


# Drugi poprawny algorytm: skalowanie do przedziału [0, 1].
class NormalizacjaMinMax(INormalizacja):
    def normalizuj(self, dane: list[float]) -> list[float]:
        mini = min(dane)
        maks = max(dane)
        if maks == mini:
            return [0.0] * len(dane)  # brak rozstępu - wynik zerowy
        return [(x - mini) / (maks - mini) for x in dane]


def main() -> None:
    print("=== LSP (Liskov Substitution Principle) | wariant AFTER ===")
    print("Opis: wszystkie implementacje INormalizacja przestrzegają tego samego kontraktu.")
    print("Dane wejściowe: 2, 4, 6, 8")
    print()

    implementacje: list[INormalizacja] = [
        NormalizacjaMaxAbs(),
        NormalizacjaZKopia(),
        NormalizacjaMinMax(),
    ]

    for normalizacja in implementacje:
        dane = [2.0, 4.0, 6.0, 8.0]
        print(f"--- {type(normalizacja).__name__} ---")
        print(f"Dane przed normalizacją: {formatuj(dane)}")
        wynik = normalizacja.normalizuj(dane)
        print(f"Wynik normalizacji: {formatuj(wynik)}")
        print(f"Oryginalne dane po normalizacji: {formatuj(dane)}")
        sprawdz_kontrakt(normalizacja)
        print()

    print("Konsekwencja: klient może podstawić dowolną implementację INormalizacja")
    print("bez zaskakujących skutków ubocznych - wszystkie trzy spełniają kontrakt.")


if __name__ == "__main__":
    main()

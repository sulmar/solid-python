"""LSP – wariant BEFORE: NormalizacjaWMiejscu modyfikuje dane wejściowe, łamiąc kontrakt."""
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

    print(f"Kontrakt OK: {type(normalizacja).__name__}")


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


# Niepoprawna implementacja: zapisuje wynik w oryginalnej liście i zwraca ją.
class NormalizacjaWMiejscu(INormalizacja):
    def normalizuj(self, dane: list[float]) -> list[float]:
        maks = max(dane)
        for i in range(len(dane)):
            # Modyfikacja danych wejściowych! (dzielenie przez 0 daje NaN, jak w C#)
            dane[i] = dane[i] / maks if maks != 0 else math.nan
        return dane  # zwrot tej samej listy


def main() -> None:
    print("=== LSP (Liskov Substitution Principle) | wariant BEFORE ===")
    print("Opis: NormalizacjaWMiejscu modyfikuje dane wejściowe, łamiąc kontrakt INormalizacja.")
    print("Dane wejściowe: 2, 4, 6, 8")
    print()

    # 1. Poprawna implementacja.
    dane_a = [2.0, 4.0, 6.0, 8.0]
    print(f"Dane przed normalizacją: {formatuj(dane_a)}")
    poprawna: INormalizacja = NormalizacjaMaxAbs()
    print(f"Wynik (MaxAbs): {formatuj(poprawna.normalizuj(dane_a))}")
    print(f"Oryginalne dane po normalizacji: {formatuj(dane_a)}")
    sprawdz_kontrakt(poprawna)
    print()

    # 2. Implementacja naruszająca kontrakt.
    dane_b = [2.0, 4.0, 6.0, 8.0]
    print(f"Dane przed normalizacją: {formatuj(dane_b)}")
    w_miejscu: INormalizacja = NormalizacjaWMiejscu()
    print(f"Wynik (WMiejscu): {formatuj(w_miejscu.normalizuj(dane_b))}")
    print(f"Oryginalne dane po normalizacji: {formatuj(dane_b)}")
    try:
        sprawdz_kontrakt(w_miejscu)
    except RuntimeError as ex:
        print(f"Wykryto naruszenie kontraktu w {type(w_miejscu).__name__}: {ex}")

    print()
    print("Konsekwencja: klient ufa interfejsowi INormalizacja, a NormalizacjaWMiejscu psuje dane źródłowe.")
    print("Podstawienie jej w miejsce INormalizacja zmienia zachowanie programu (naruszenie LSP).")


if __name__ == "__main__":
    main()

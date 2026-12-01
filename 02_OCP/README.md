# OCP – Open/Closed Principle (zasada otwarte-zamknięte)

## Definicja

Moduły powinny być otwarte na rozszerzanie, ale zamknięte na modyfikację. Nowe zachowanie dodajemy przez nowy kod, a nie przez edycję działającego kodu.

Ważne: sama instrukcja wyboru (`switch` w C#, `if/elif` w Pythonie) nie narusza OCP. Problemem jest to, że każdy nowy przypadek wymaga edycji istniejącej metody.

## Problem

Klasa `KalkulatorStatystyk` wybiera algorytm w metodzie `oblicz`. Dodanie nowego algorytmu (na przykład mediany) wymaga zmiany tej metody.

## Wariant Before

Plik: `Before/main.py`

- `KalkulatorStatystyk.oblicz(algorytm, dane)` używa łańcucha `if/elif` z przypadkami `srednia` i `rozstep`.
- Program próbuje obliczyć medianę, która nie jest obsługiwana. Metoda rzuca `ValueError`, a program wypisuje `Błąd: Nieznany algorytm: mediana`.
- Konsekwencja: aby dodać medianę, trzeba dopisać przypadek do istniejącej metody.

## Wariant After

Plik: `After/main.py`

- Klasa bazowa `IStatystyka` (`abc.ABC`) z atrybutem `nazwa` i metodą abstrakcyjną `oblicz(dane)`.
- Osobne klasy: `Srednia`, `Rozstep`, `Mediana`.
- `KalkulatorStatystyk.oblicz(algorytmy, dane)` nie zna konkretnych algorytmów. Działa na liście obiektów `IStatystyka` i zwraca wyniki w słowniku.
- `main()` tworzy listę algorytmów. Dodanie nowego algorytmu to nowa klasa i jedna linia w tej liście.

## Najważniejsze różnice w kodzie

| Aspekt | Before | After |
|---|---|---|
| Wybór algorytmu | `if/elif` po nazwie tekstowej | Polimorfizm: lista obiektów `IStatystyka` |
| Dodanie mediany | Edycja metody `oblicz` | Nowa klasa `Mediana` i wpis do listy |
| Istniejące klasy | Trzeba je zmienić | Nie są zmieniane |
| Nieobsługiwany algorytm | Wyjątek w trakcie działania | Brak takiej możliwości, bo algorytm jest obiektem |

Uwaga dla studentów: jedyne miejsce, w którym trzeba coś dopisać po dodaniu algorytmu, to lista w `main()`. To punkt składania aplikacji, a nie kod algorytmu. Dzięki temu algorytmy i kalkulator pozostają zamknięte na zmiany.

## Korzyści z refaktoryzacji

- Nowe algorytmy nie ryzykują uszkodzenia działających.
- Każdy algorytm można testować osobno.
- Kod wykonujący obliczenia jest stabilny, a rozszerzanie polega na dodawaniu klas.

## Zadanie dla studenta

Dodaj klasę `Maksimum`, która dziedziczy po `IStatystyka` i zwraca największą wartość w liście. Zarejestruj ją w liście algorytmów w `After/main.py` i sprawdź wynik. Nie zmieniaj klas `Srednia`, `Rozstep`, `Mediana` ani `KalkulatorStatystyk`.

## Pytanie kontrolne

Co musisz zmienić w wariancie After, aby dodać nowy algorytm statystyczny? Czy w wariancie Before wystarczyłoby to samo? Dlaczego?

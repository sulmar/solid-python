# DIP – Dependency Inversion Principle (zasada odwrócenia zależności)

## Definicja

1. Moduły wysokiego poziomu nie powinny zależeć od modułów niskiego poziomu. Oba powinny zależeć od abstrakcji.
2. Abstrakcje nie powinny zależeć od szczegółów. Szczegóły powinny zależeć od abstrakcji.

## Problem

Logika analizy pomiarów (`Analiza`) bezpośrednio tworzy konkretną klasę `ZapisDoPliku`. Zmiana sposobu zapisu wymaga edycji logiki analizy.

## Wariant Before

Plik: `Before/main.py`

- Klasa `Analiza` w metodzie `wykonaj` tworzy `ZapisDoPliku()`.
- Logika analizy zna mechanizm zapisu.
- Program wypisuje wynik `Średnia: 5, Mediana: 5, Rozstęp: 6` i informację, że zmiana zapisu wymaga edycji `Analiza`.

## Wariant After

Plik: `After/main.py`

- Klasa bazowa `IZapisRaportu` (`abc.ABC`) z metodą `zapisz(raport)`.
- Trzy implementacje: `ZapisDoPliku`, `ZapisDoKonsoli`, `ZapisWPamieci`.
- `Analiza` otrzymuje `IZapisRaportu` przez konstruktor i nie zna konkretnej klasy.
- `main()` wybiera implementację i uruchamia tę samą `Analiza` trzy razy.
- `ZapisWPamieci` pozwala sprawdzić raport bez systemu plików: program porównuje go z oczekiwanym tekstem i wypisuje `Weryfikacja raportu: OK`.

## Najważniejsze różnice w kodzie

| Aspekt | Before | After |
|---|---|---|
| Zależność `Analiza` | Od konkretnej klasy `ZapisDoPliku` | Od klasy bazowej `IZapisRaportu` |
| Tworzenie zależności | Wewnątrz `Analiza` (`ZapisDoPliku()`) | Przez konstruktor, z zewnątrz |
| Zmiana sposobu zapisu | Edycja `Analiza` | Nowa klasa dziedzicząca po `IZapisRaportu` |
| Testowanie raportu | Wymaga pliku | Możliwe w pamięci (`ZapisWPamieci`) |

## DIP a Dependency Injection

- **DIP** (Dependency Inversion Principle) to **zasada projektowa**: kierunek zależności idzie w stronę abstrakcji. Mówi, *od czego* powinna zależeć klasa.
- **DI** (Dependency Injection) to **technika**: sposób dostarczenia zależności z zewnątrz, na przykład przez konstruktor. Mówi, *jak* zależność trafia do klasy.
- Kontener DI to narzędzie, które automatyzuje wstrzykiwanie. W tym projekcie go nie używamy: `main()` tworzy obiekty ręcznie.

Wariant After stosuje zarówno DIP (zależność od `IZapisRaportu`), jak i DI (przekazanie implementacji przez konstruktor). Można jednak zastosować DIP bez kontenera, a DI bez zasady, która mówi, od czego zależeć.

## Korzyści z refaktoryzacji

- `Analiza` nie zmienia się przy dodawaniu nowych sposobów zapisu.
- Logikę analizy można sprawdzić bez systemu plików.
- Łatwo zamienić implementację zapisu, na przykład podczas testów.

## Zadanie dla studenta

Dodaj klasę `ZapisWielkimiLiterami`, która dziedziczy po `IZapisRaportu` i wypisuje raport w wielkich literach (`str.upper()`). Podłącz ją w `After/main.py` do `Analiza` bez zmieniania samej klasy `Analiza`.

## Pytanie kontrolne

Czym różni się DIP od DI? Czy można zastosować DIP bez kontenera DI? Podaj przykład z tego projektu.

# ISP – Interface Segregation Principle (zasada segregacji interfejsów)

## Definicja

Klienci nie powinni być zmuszani do zależności od metod, których nie używają. Lepiej mieć kilka wąskich interfejsów niż jeden gruby.

## Problem

Interfejs `IRaport` łączy zapis i odczyt. Klasa, która tylko zapisuje (np. do konsoli), musi implementować także `Odczytaj`, której nie obsługuje. Klient, który publikuje raport, zależy od metody odczytu, mimo że jej nie wywołuje.

## Wariant Before

Plik: `Before/main.py`

- `IRaport` (klasa bazowa `abc.ABC`) z metodami `zapisz` i `odczytaj`.
- `ZapisDoPliku` implementuje obie metody.
- `ZapisDoKonsoli` implementuje `odczytaj` jako rzucającą `io.UnsupportedOperation`. Program przechwytuje wyjątek i wypisuje `Błąd: Konsola nie obsługuje odczytu raportu.`
- `PublikatorRaportu` przyjmuje `IRaport`, więc zależy od `Odczytaj`, choć używa tylko `Zapisz`.

## Wariant After

Plik: `After/main.py`

- `IZapisRaportu` z metodą `zapisz`.
- `IOdczytRaportu` z metodą `odczytaj`.
- `ZapisDoPliku` dziedziczy po obu interfejsach.
- `ZapisDoKonsoli` dziedziczy wyłącznie po `IZapisRaportu`.
- `PublikatorRaportu` przyjmuje `IZapisRaportu`.

## Najważniejsze różnice w kodzie

| Aspekt | Before | After |
|---|---|---|
| Interfejsy | Jeden `IRaport` (2 metody) | `IZapisRaportu` (1 metoda) i `IOdczytRaportu` (1 metoda) |
| `ZapisDoKonsoli` | Udaje odczyt, rzuca wyjątek | Nie ma metody odczytu |
| Zależność publikatora | Od pełnego `IRaport` | Tylko od `IZapisRaportu` |
| Błędy w czasie działania | Możliwy `io.UnsupportedOperation` | Sprawdzanie typów (mypy) wykrywa błędne użycie przed uruchomieniem |

## Dlaczego klient nie powinien zależeć od metody Odczytaj

- `PublikatorRaportu` nie odczytuje raportu, więc zmiany w odczycie nie powinny go dotykać.
- Każda nowa klasa zapisu musiałaby udawać odczyt, co prowadzi do wyjątków i zaskoczeń.
- Mniejszy interfejs jest łatwiejszy do zrozumienia, zaimplementowania i zastąpienia w testach.

## Korzyści z refaktoryzacji

- Klasy implementują tylko to, co potrafią.
- Błędne użycie (odczyt z konsoli) jest wykrywane przez narzędzie do sprawdzania typów, a nie przez wyjątek w czasie działania.
- Klienci zależą tylko od tego, czego potrzebują.

Uwaga: Python sprawdza typy w trakcie działania, więc sam interpreter nie zgłosi błędu przy `IOdczytRaportu(...) = ZapisDoKonsoli()`. Taki błąd łapie dopiero **mypy** (`pip install mypy`, potem `mypy 04_ISP/After/main.py`).

## Zadanie dla studenta

Dodaj interfejs `IUsuwanieRaportu` z metodą `usun()` i zaimplementuj go wyłącznie w `ZapisDoPliku` (w `After/main.py`), wywołując `Path.unlink`. Nie dodawaj tej metody do `IZapisRaportu` ani do `ZapisDoKonsoli`.

## Pytanie kontrolne

Dlaczego w wariancie After `ZapisDoKonsoli` nie dziedziczy po `IOdczytRaportu`? Co się stanie, jeśli spróbujesz napisać `odczyt: IOdczytRaportu = ZapisDoKonsoli()`? Jak to zobaczysz w Pythonie i co pokaże mypy?

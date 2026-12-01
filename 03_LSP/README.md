# LSP – Liskov Substitution Principle (zasada podstawiania Liskov)

## Definicja

Obiekt klasy pochodnej (implementacji) powinien dać się użyć w miejsce obiektu typu bazowego bez zmiany poprawności programu. Implementacja musi przestrzegać kontraktu interfejsu, w tym tego, czego nie widać w sygnaturze metody: nie może wprowadzać skutków ubocznych, których klient się nie spodziewa.

## Problem

Dwie implementacje tego samego interfejsu zachowują się inaczej. Klient, który zakłada zgodność z kontraktem, dostaje dane zmodyfikowane bez ostrzeżenia.

Kontrakt `INormalizacja`:

- przyjmuje niepustą listę poprawnych liczb,
- zwraca **nową** listę o tej samej długości,
- **nie modyfikuje** danych wejściowych,
- obsługuje listę zawierającą same zera.

## Wariant Before

Plik: `Before/main.py`

- `NormalizacjaMaxAbs` – poprawna: dzieli każdy element przez maksimum modułów i zwraca nową listę.
- `NormalizacjaWMiejscu` – niepoprawna: zapisuje wynik w liście wejściowej i zwraca **tę samą** listę.
- Program wypisuje dane przed normalizacją, wynik i oryginalne dane po normalizacji. Dla `NormalizacjaWMiejscu` oryginał to już `0.25, 0.5, 0.75, 1`.
- Funkcja `sprawdz_kontrakt` wykrywa naruszenie, rzuca `RuntimeError`, a program wypisuje komunikat `Wykryto naruszenie kontraktu w NormalizacjaWMiejscu: dane wejściowe zostały zmodyfikowane.`

## Wariant After

Plik: `After/main.py`

- `NormalizacjaMaxAbs` – bez zmian, poprawna.
- `NormalizacjaZKopia` – poprawiona wersja dawnej `NormalizacjaWMiejscu`. Pracuje na kopii listy (`list(dane)`), więc oryginał pozostaje nietknięty.
- `NormalizacjaMinMax` – drugi poprawny algorytm: skalowanie do przedziału `[0, 1]`. Dla danych `2, 4, 6, 8` daje `0, 0.333, 0.667, 1`.
- Każda implementacja przechodzi `sprawdz_kontrakt` i wypisuje `Kontrakt: OK`.

## Najważniejsze różnice w kodzie

| Aspekt | Before (`NormalizacjaWMiejscu`) | After (`NormalizacjaZKopia`) |
|---|---|---|
| Praca na danych | Bezpośrednio na liście wejściowej | Na kopii (`list(dane)`) |
| Wartość zwracana | Ta sama lista (`return dane`) | Nowa lista |
| Dane wejściowe po wywołaniu | Zmienione | Bez zmian |
| Wynik kontroli | Naruszenie kontraktu | Kontrakt OK |

Uwaga o tożsamości: sprawdzenie `wynik is wejscie` odpowiada w Pythonie C#-owemu `ReferenceEquals`. Porównanie `==` sprawdza tylko zawartość, więc nie wykryłoby zwrotu tej samej listy.

## Korzyści z refaktoryzacji

- Klient może bezpiecznie podstawić dowolną implementację `INormalizacja`.
- Kontrakt jest jawny i sprawdzalny, bez zewnętrznych bibliotek testowych.
- Błędy typu „cicha modyfikacja danych” zostają wykryte wcześnie.

## Zadanie dla studenta

Napisz klasę `NormalizacjaTaSamaTablica`, która dziedziczy po `INormalizacja` i zwraca dokładnie tę samą listę, którą dostała (bez kopiowania). Dodaj ją do `After/main.py`, uruchom `sprawdz_kontrakt` i sprawdź, czy zgłasza błąd z komunikatem „zwrócono tę samą tablicę zamiast nowej”. Zauważ, że ta implementacja nie modyfikuje danych wejściowych, więc złapie ją dopiero test tożsamości obiektu (`is`).

## Pytanie kontrolne

Dlaczego `NormalizacjaWMiejscu` narusza LSP, mimo że dla danych `2, 4, 6, 8` zwraca poprawne wartości `0.25, 0.5, 0.75, 1`?

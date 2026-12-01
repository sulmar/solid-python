# SOLID.Demo – zasady SOLID na przykładzie analizy pomiarów (Python)

Projekt dydaktyczny w Pythonie, który pokazuje wszystkie pięć zasad SOLID na jednym, prostym zadaniu: analizie zestawu pomiarów (dane: `2, 4, 6, 8`).

To jest wersja Python projektu [solid-csharp](https://github.com/sulmar/solid-csharp). Każdy program robi dokładnie to samo co odpowiednik w C#, a kod i komentarze są przepisane tak, żeby oba repozytoria można było omawiać równolegle.

Każda zasada ma dwa warianty:

- **Before** – kod naruszający zasadę, z widocznymi problemami projektowymi.
- **After** – kod po refaktoryzacji, zgodny z zasadą.

Oba warianty realizują tę samą funkcjonalność, więc różnice dotyczą struktury, zależności i możliwości rozszerzania.

## Wprowadzenie do SOLID

SOLID to zbiór pięciu zasad projektowania obiektowego, które mają ułatwiać utrzymanie i rozwijanie oprogramowania:

| Litera | Zasada | Opis |
|---|---|---|
| **S** | Single Responsibility Principle (SRP) | Klasa ma jedną odpowiedzialność, czyli jeden powód do zmiany. |
| **O** | Open/Closed Principle (OCP) | Kod powinien być otwarty na rozszerzanie, a zamknięty na modyfikację istniejących części. |
| **L** | Liskov Substitution Principle (LSP) | Implementacja może zastąpić inną, jeśli przestrzega tego samego kontraktu. |
| **I** | Interface Segregation Principle (ISP) | Klienci nie powinni zależeć od metod, których nie używają. |
| **D** | Dependency Inversion Principle (DIP) | Moduły wysokiego poziomu zależą od abstrakcji, a nie od konkretnych klas. |

## Struktura repozytorium

```
solid-python/
├── pyproject.toml          metadane projektu (Python 3.12+, bez zależności)
├── README.md               ten plik
├── 00_Start/               punkt wyjścia: main.py, pomiary.txt
├── 01_SRP/
│   ├── README.md
│   ├── Before/main.py      skrypt (naruszenie)
│   └── After/main.py       skrypt (po refaktoryzacji)
├── 02_OCP/                 jak wyżej
├── 03_LSP/                 jak wyżej
├── 04_ISP/                 jak wyżej
└── 05_DIP/                 jak wyżej
```

Każdy wariant (`Before` i `After`) to osobny skrypt `main.py`. Skrypty nie importują wspólnych modułów i działają niezależnie od siebie, tak jak projekty w wersji C#.

Plik `pomiary.txt` znajduje się w `00_Start`. Projekty SRP odczytują go ścieżką względną do położenia skryptu, więc nie trzeba go nigdzie kopiować.

## Wymagania

Wymagany jest **Python 3.12** lub nowszy. Projekt nie korzysta z żadnych zewnętrznych bibliotek. Sprawdzenie wersji:

```bash
python3 --version
```

## Uruchamianie przykładów

Każdy przykład można uruchomić osobno, z katalogu głównego repozytorium:

```bash
python3 00_Start/main.py

python3 01_SRP/Before/main.py
python3 01_SRP/After/main.py

python3 02_OCP/Before/main.py
python3 02_OCP/After/main.py

python3 03_LSP/Before/main.py
python3 03_LSP/After/main.py

python3 04_ISP/Before/main.py
python3 04_ISP/After/main.py

python3 05_DIP/Before/main.py
python3 05_DIP/After/main.py
```

Programy, które zapisują raport do pliku (`00_Start`, SRP, ISP, DIP), tworzą `raport.txt` obok swojego `main.py`. Plik jest ignorowany przez Git. Pozostałe przykłady (OCP, LSP) nie zapisują plików.

Każdy program wypisuje nazwę zasady, wariant (Before/After), opis, dane wejściowe, wynik oraz informację o konsekwencji decyzji projektowej.

## Oczekiwane wyniki

Dla danych `2, 4, 6, 8`:

| Wielkość | Wynik |
|---|---|
| Średnia | 5 |
| Mediana | 5 |
| Rozstęp | 6 |
| Normalizacja względem maksimum | 0.25, 0.5, 0.75, 1 |

## Różnice względem wersji C#

- Nazwy plików: `Program.cs` → `main.py`, a `.csproj` nie są potrzebne (brak kroku kompilacji).
- Nazwy metod są zapisane w stylu Pythona (`snake_case`): `Oblicz` → `oblicz`, `Wczytaj` → `wczytaj`. Nazwy klas zostają bez zmian (`KalkulatorStatystyk`, `IZapisRaportu`).
- Interfejsy są klasami bazowymi `abc.ABC`, a w wariancie OCP Before zamiast `switch` użyto `if/elif`.
- Zamiast `ArgumentException`, `InvalidOperationException` i `NotSupportedException` używane są `ValueError`, `RuntimeError` i `io.UnsupportedOperation`.
- Tablice `double[]` zastąpiono listami `list[float]`.
- Ponieważ w Pythonie nie ma `Clone` ani `ReferenceEquals`, kopię robi `list(dane)`, a tożsamość obiektu sprawdza operator `is`.

## Podsumowanie zasad

| Zasada | Problem pokazany w Before | Kluczowa zmiana w After | Skrypty |
|---|---|---|---|
| **SRP** | Jedna klasa `AnalizaPomiarow` czyta dane, liczy i zapisuje raport | Trzy klasy: `CzytnikPomiarow`, `KalkulatorStatystyk`, `ZapisDoPliku`; `main()` koordynuje | `01_SRP/Before`, `01_SRP/After` |
| **OCP** | `if/elif` w `KalkulatorStatystyk.oblicz`; nowy algorytm wymaga edycji metody | Klasa bazowa `IStatystyka` i osobne klasy: `Srednia`, `Rozstep`, `Mediana` | `02_OCP/Before`, `02_OCP/After` |
| **LSP** | `NormalizacjaWMiejscu` modyfikuje dane wejściowe, łamiąc kontrakt | Implementacje zgodne z kontraktem (`NormalizacjaZKopia`, `NormalizacjaMinMax`) i sprawdzenie kontraktu | `03_LSP/Before`, `03_LSP/After` |
| **ISP** | Gruby interfejs `IRaport` (zapisz + odczytaj); `ZapisDoKonsoli` rzuca wyjątek | Interfejsy `IZapisRaportu` i `IOdczytRaportu`; klient publikujący zależy tylko od zapisu | `04_ISP/Before`, `04_ISP/After` |
| **DIP** | `Analiza` sama tworzy `ZapisDoPliku` | `Analiza` dostaje `IZapisRaportu` przez konstruktor; wybór implementacji w `main()` | `05_DIP/Before`, `05_DIP/After` |

## Proponowana kolejność omawiania

1. **00_Start** – punkt odniesienia: prosty program, bez interfejsów i dodatkowych klas. Pokazuje wczytywanie, obliczenia, wyświetlanie i zapis.
2. **SRP** – Before, potem After. Pytanie prowadzące: co zmieni się, gdy dane będą oddzielone średnikiem?
3. **OCP** – Before (dodanie mediany wymaga edycji), potem After (dodanie mediany to nowa klasa).
4. **LSP** – Before (naruszenie kontraktu wykryte przez `sprawdz_kontrakt`), potem After (wszystkie implementacje przechodzą sprawdzenie).
5. **ISP** – Before (`ZapisDoKonsoli` udaje odczyt), potem After (interfejsy rozdzielone).
6. **DIP** – Before (`Analiza` zależy od `ZapisDoPliku`), potem After (wstrzykiwanie przez konstruktor, trzy implementacje zapisu, weryfikacja w pamięci).

Dobrze jest otworzyć `Before/main.py` i `After/main.py` obok siebie i porównać je w tej samej kolejności.

## Dokumentacja poszczególnych zasad

- [01_SRP/README.md](01_SRP/README.md)
- [02_OCP/README.md](02_OCP/README.md)
- [03_LSP/README.md](03_LSP/README.md)
- [04_ISP/README.md](04_ISP/README.md)
- [05_DIP/README.md](05_DIP/README.md)

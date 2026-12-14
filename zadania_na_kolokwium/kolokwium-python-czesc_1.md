# Kolokwium

**Czas pracy — 60 minut. Maksymalny wynik — 20 punktów.**

Zakres obejmuje materiał zajęć 2–4 — typy danych, konwersje, warunki, pętle i listy. Każde zadanie zapisz w osobnym pliku pod nazwą podaną w poleceniu. Każda linia wejścia odpowiada jednemu wywołaniu `input()` bez komunikatu w nawiasach. Zachowaj podany format wyjścia. Możesz przyjąć dane zgodne z opisem.

Korzystaj z podstawowego Pythona. Obliczenia wykonuj za pomocą warunków i pętli. Nie używaj bibliotek, funkcji `sum()`, `min()`, `max()`, `sorted()`, metod `count()` i `sort()` ani list składanych. Definiowanie własnych funkcji nie jest wymagane. Zadania są niezależne, a częściowe rozwiązania mogą otrzymać część punktów.

## Zadanie 1. Dzielenie — 2 punkty

Wczytaj dwie liczby jako `float`. Jeśli druga liczba jest różna od zera, wypisz iloraz pierwszej przez drugą. W przeciwnym przypadku wypisz `Nie można dzielić przez zero`. Użyj `if` i `else`.

Zapisz rozwiązanie w `zadanie_01.py`.

**Przykładowe wejście 1**

```text
9
2
```

**Przykładowe wyjście 1**

```text
4.5
```

**Przykładowe wejście 2**

```text
9
0
```

**Przykładowe wyjście 2**

```text
Nie można dzielić przez zero
```

**Punktacja**

- 1 pkt — konwersja na `float` i poprawne dzielenie.
- 1 pkt — obsługa dzielnika równego zero i format wyjścia.

## Zadanie 2. Suma liczb nieparzystych — 3 punkty

Wczytaj dodatnią liczbę całkowitą `n`. Za pomocą pętli przejdź przez liczby od 1 do `n` włącznie i oblicz sumę tych, które są nieparzyste. Wypisz tylko wynik.

Zapisz rozwiązanie w `zadanie_02.py`.

**Przykładowe wejście**

```text
8
```

**Przykładowe wyjście**

```text
16
```

**Punktacja**

- 1 pkt — poprawny zakres pętli.
- 1 pkt — wybór liczb nieparzystych.
- 1 pkt — poprawna suma i wynik również dla `n = 1`.

## Zadanie 3. Wczytywanie do minus jedynki — 4 punkty

Wczytuj liczby całkowite za pomocą `while`, aż użytkownik poda -1. Wypisz sumę i liczbę wprowadzonych wartości. Końcowa wartość -1 nie jest liczona. Pozostałe liczby ujemne oraz zero są dozwolone i są uwzględniane. Jeżeli pierwszą wartością jest -1, oba wyniki wynoszą 0.

Zapisz rozwiązanie w `zadanie_03.py`.

**Przykładowe wejście**

```text
6
-2
0
5
-1
```

**Przykładowe wyjście**

```text
Suma: 9
Liczba wartości: 4
```

**Punktacja**

- 1 pkt — odczyt danych pętlą `while` i zakończenie na -1.
- 1 pkt — poprawna suma.
- 1 pkt — poprawna liczba wartości bez końcowej -1.
- 1 pkt — obsługa -1 jako pierwszej wartości i format wyjścia.

## Zadanie 4. Najmniejsza wartość i jej indeks — 5 punktów

Wczytaj dodatnią liczbę całkowitą `n`, następnie `n` liczb całkowitych i zapisz je na liście. Za pomocą pętli i warunków znajdź najmniejszą wartość oraz indeks jej pierwszego wystąpienia. Indeksy numeruj od zera. Jeśli szukana wartość występuje kilka razy, wypisz najmniejszy z odpowiadających jej indeksów.

Początkową szukaną wartość pobierz z pierwszego elementu listy. Nie używaj metod `index()` ani `count()` ani funkcji `min()` i `max()`. Zapisz rozwiązanie w `zadanie_04.py`.

**Przykładowe wejście**

```text
5
3
-8
2
-8
1
```

**Przykładowe wyjście**

```text
Najmniejsza: -8
Indeks: 1
```

**Punktacja**

- 1 pkt — poprawne wczytanie listy.
- 1 pkt — inicjalizacja szukanej wartości pierwszym elementem i poprawne przejście przez listę.
- 1 pkt — znalezienie poprawnej wartości, również dla liczb ujemnych.
- 1 pkt — indeks pierwszego wystąpienia, również przy powtórzeniach.
- 1 pkt — poprawny format i obsługa listy z jednym elementem.

## Zadanie 5. Wyniki poniżej progu — 6 punktów

Wczytaj dodatnią liczbę studentów `n`. Następnie dla każdego studenta wczytaj wynik całkowity od 0 do 100 włącznie. Jeżeli wynik jest poza zakresem, wypisz `Niepoprawny wynik` i ponawiaj odczyt dla tego samego studenta. Użyj pętli `for` z wewnętrzną pętlą `while`. Poprawne wyniki zapisuj na liście.

Po zebraniu wyników wczytaj całkowity próg `p` z zakresu 0–100. Przejdź przez listę i policz wyniki ściśle mniejsze od `p` oraz ich sumę. Wypisz listę wszystkich poprawnych wyników i oba obliczone wyniki. Jeśli żaden wynik nie jest mniejszy od progu, licznik i suma wynoszą 0.

Zapisz rozwiązanie w `zadanie_05.py`.

**Przykładowe wejście**

```text
3
30
105
50
40
50
```

**Przykładowe wyjście**

```text
Niepoprawny wynik
Wyniki: [30, 50, 40]
Poniżej progu: 2
Suma poniżej progu: 70
```

**Punktacja**

- 1 pkt — obsługa kolejnych studentów przez `for`.
- 2 pkt — ponawianie błędnego odczytu przez `while`, poprawne granice 0 i 100, komunikat.
- 1 pkt — zapis dokładnie `n` poprawnych wyników na liście i wczytanie progu.
- 1 pkt — poprawne zliczenie wyników ściśle mniejszych od progu.
- 1 pkt — suma, format wyjścia i obsługa braku wyników poniżej progu.

## Oddanie pracy

Umieść pliki w folderze `kolokwium`, dodaj folder do swojego repozytorium na GitHubie i wyślij prowadzącemu link do tego folderu. W przypadku prywatnego repozytorium zapewnij prowadzącemu dostęp.

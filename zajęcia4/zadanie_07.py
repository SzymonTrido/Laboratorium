n = int(input())
szukana = int(input())
liczby = []
for i in range(n):
    liczba = int(input())
    liczby.append(liczba)
licznik = 0
for i in range(n):
    if liczby[i] == szukana:
        print(f"Indeks: {i}")
    licznik = licznik + 1
if licznik == 0:
    print("Nie znaleziono")            
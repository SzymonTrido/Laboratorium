suma = 0
licznik = 0
liczba = int(input())
while liczba != -1:
    suma = suma + liczba
    licznik = licznik + 1
    liczba = int(input())
print(f"Suma: {suma}")
print(f"Liczba wartości: {licznik}")    
n= int(input())
liczby = []
for i in range(n):
    liczba = int(input())
    liczby.append(liczba)
najmniejsza_wartość = liczby[0]
indeks_pierwszego = 0
for indeks in range(1, len(liczby)):
    if liczby[indeks] < najmniejsza_wartość:
        najmniejsza_wartość = liczby[indeks]
        indeks_pierwszego = indeks
print(f"Najmniejsza: {najmniejsza_wartość}")
print(f"Indeks: {indeks_pierwszego}")            
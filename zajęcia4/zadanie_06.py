n = int(input())
liczby = []

for i in range(n):
    wynik = int(input())
    while wynik < 0 or wynik > 100:
        print("Niepoprawny wynik")
        wynik = int(input())
    liczby.append(wynik)
suma=0
zaliczenia=0
for i in range(n):
    suma = suma + liczby[i]
    if liczby[i]>=50:
        zaliczenia = zaliczenia + 1
średnia = suma/n
print(f"Wyniki: {liczby}")
print(f"Średnia: {średnia}")
print(f"Liczba zaliczeń: {zaliczenia}")

    
   
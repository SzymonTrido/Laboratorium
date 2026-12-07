def suma_liczb(liczby):
    suma = 0
    for i in range(len(liczby)):
        suma = suma + liczby[i]
    return suma
n = int(input())
lista_liczb = []
for i in range(n):
    element = int(input())
    lista_liczb.append(element)
wynik = suma_liczb(lista_liczb)
print(f"Wynik:{wynik}")        
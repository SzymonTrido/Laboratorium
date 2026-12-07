def dodatnie(liczby):
    wynik = []
    for i in range(len(liczby)):
        if liczby[i]>0:
            wynik.append(liczby[i])
    return wynik                
n = int(input())
oryginalna = []
for i in range(n):
    element = int(input())
    oryginalna.append(element)
filtracja = dodatnie(oryginalna) 
print(f"Oryginalna: {oryginalna}")
print(f"Dodatnie: {filtracja}")   
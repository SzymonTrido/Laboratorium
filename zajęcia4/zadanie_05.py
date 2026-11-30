n = int(input())
liczby = []
for i in range(n):
    liczba = int(input())
    liczby.append(liczba)
maks = liczby[0]
for i in range(1, len(liczby)):
    if liczby[i] > maks:
        maks = liczby[i]
print(f"Największa: {maks}")            

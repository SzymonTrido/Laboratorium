n = int(input())
liczby = []
for i in range(n):
    liczby.append(int(input()))
suma = 0
for liczba in liczby:
    suma = suma + liczba
średnia = (suma / len(liczby)) 
print(f"Suma: {suma}")
print(f"Średnia: {średnia}")       

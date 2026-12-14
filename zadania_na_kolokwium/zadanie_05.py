n = int(input())
wyniki = []
for i in range(n):
    wynik = int(input())
    while wynik < 0 or wynik > 100:
        print("Niepoprawny wynik")
        wynik = int(input())
    wyniki.append(wynik)
p = int(input())    
suma = 0
licznik = 0
for element in wyniki:
    if element < p:
        suma = suma + element
        licznik = licznik + 1
print(wyniki)
print(f"Poniżej progu: {licznik}")
print(f"Suma poniżej progu: {suma}")        


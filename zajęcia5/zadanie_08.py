def wczytaj_wynik():
    wynik = int(input())
    while wynik < 0 or wynik > 100:
        print("Niepoprawny wynik")
        wynik = int(input())
    return wynik    
        
n = int(input())
wyniki = []
for i in range(n):
    poprawny_wynik = wczytaj_wynik()
    wyniki.append(poprawny_wynik)
print(f"Wyniki: {wyniki}")    

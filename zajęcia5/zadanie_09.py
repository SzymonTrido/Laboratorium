def wczytaj_wynik():
    wynik = int(input())
    while wynik < 0 or wynik > 100:
        print("Niepoprawny wynik")
        wynik = int(input())
    return wynik
def suma_liczb(liczby):
    suma = 0
    for i in range(len(liczby)):
        suma = suma + liczby[i]
    return suma
def średnia(wyniki):
    return suma_liczb(wyniki) / len(wyniki)
def liczba_zaliczeń(wyniki):
    licznik = 0
    for i in range(len(wyniki)):
        if wyniki[i]>=50:
            licznik = licznik + 1
    return licznik           
        
n = int(input())
wyniki = []
for i in range(n):
    poprawny_wynik = wczytaj_wynik()
    wyniki.append(poprawny_wynik)
śr = średnia(wyniki)
zaliczenia = liczba_zaliczeń(wyniki)   
print(f"Wyniki: {wyniki}") 
print(f"Średnia: {śr}")
print(f"Zaliczonko: {zaliczenia}")


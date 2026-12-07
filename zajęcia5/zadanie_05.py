def czy_parzysta(liczba):
    if liczba % 2 == 0:
        return True
    else:
        return False
liczba_właściwa = int(input())
warunek = czy_parzysta(liczba_właściwa)
if warunek == True:
    print("Parzysta")
else:
    print("Nieparzysta")    
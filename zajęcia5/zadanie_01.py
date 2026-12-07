imie_pierwszy = input()
punkty_pierwszy = int(input())
if punkty_pierwszy <= 54:
    ocena_pierwsza = 2
else:
    if punkty_pierwszy <= 69:
        ocena_pierwsza = 3
    else:
        if punkty_pierwszy <= 89:
            ocena_pierwsza = 4
        else:
            ocena_pierwsza = 5
imie_drugi = input()
punkty_drugi = int(input())
if punkty_drugi <= 54:
    ocena_druga = 2
else:
    if punkty_drugi <= 69:
        ocena_druga = 3
    else:
        if punkty_drugi <= 89:
            ocena_druga = 4
        else:
            ocena_druga = 5
imie_trzeci = input()
punkty_trzeci = int(input())
if punkty_trzeci <= 54:
    ocena_trzecia = 2
else:
    if punkty_trzeci <= 69:
        ocena_trzecia = 3
    else:
        if punkty_trzeci <= 89:
            ocena_trzecia = 4
        else:
            ocena_trzecia = 5    
print(f"{imie_pierwszy}: {ocena_pierwsza}")
print(f"{imie_drugi}: {ocena_druga}")
print(f"{imie_trzeci}: {ocena_trzecia}")                                            
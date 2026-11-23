n = int(input())
poprawne = 0
for liczba in range(1, n + 1):
    print(f"Podaj kwadrat liczby {liczba}")
    próby = 0
    zaliczona = False
    while próby < 3 and not zaliczona:
        odpowiedź = int(input())
        próby = próby + 1
        if odpowiedź == liczba * liczba:
            print("Poprawna odpowiedź")
            poprawne = poprawne + 1
            zaliczona = True
        else:
            print("Błędna odpowiedź")
print(f"Poprawne rozwiązanie {poprawne}")                

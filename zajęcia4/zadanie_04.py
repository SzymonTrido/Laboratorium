n = int(input())
liczby = []
for i in range(n):
    liczba = int(input())
    liczby.append(liczba)
dodatnie = []
for x in liczby:
    if x > 0:
        dodatnie.append(x)
print(f"Dodatnie: {dodatnie}")
print(f"Liczba dodatnich: {len(dodatnie)}")            
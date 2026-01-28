import random

kertaat = int(input("Anna kertojen määrä: "))
summa = 0

for _ in range(kertaat):
    summa += random.randint(1, 6)

print(summa)
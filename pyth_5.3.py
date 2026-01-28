alkulu = int(input("kirjoitta luku: "))
for i in range(2,alkulu//2+1):
    if alkulu%i == 0:
        print("luku on alkuluku")
        break
else:
    print("luku ei o alkuluku")
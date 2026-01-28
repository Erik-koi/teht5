numbers = []

while True:
    s = input("Enter a number: ")
    if s == "":
        break
    numbers.append(int(s))

numbers.sort()

for n in numbers:
    print(n)
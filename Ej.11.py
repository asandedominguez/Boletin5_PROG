n = int(input("Dame un número: "))
while n > 0:
    for i in range (1,11):
        i = i * n
        print(i)
    n = int(input("Dame un número: "))
    if n == 0:
        break
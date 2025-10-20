suma = 0
for i in range (10):
    n = int(input("Dame un número: "))
    if n == 999:
        break
    suma+=n
print(suma)
n = int(input("Dame un número: "))
for i in range (1, n+1):
    print(" " * (n - i) + "* " * i)
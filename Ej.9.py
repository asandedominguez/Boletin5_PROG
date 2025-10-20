ceros = 0
positivo = 0
negativo = 0
for i in range (10):
    num = int(input("Dame 10 números: "))
    if num == 0:
        ceros = ceros + 1
    elif num >= 1:
        positivo = positivo + 1
    elif num <= -1:
        negativo = negativo+ 1
print("As introducido", ceros, "ceros")
print("As introducido", positivo, "números positivos")
print("As introducido", negativo, "números negatvos")
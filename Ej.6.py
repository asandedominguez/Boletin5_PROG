n = int(input("Cuantos número quieres: "))
for i in range (1,n+1):
    p = int(input("Dame el número: "))
    fact = 1
    for r in range (fact, p+1):
        fact = fact*r
        print(fact)
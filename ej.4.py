n1 = int(input("Dame el 1º número: "))
n2 = int(input("Dame el 2º número: "))
if n1 > n2:
    for i in range (n2,n1+1):
        if i % 2==0:
            print(i)
elif n2 > n1:
    for i in range (n1,n2+1):
        if i % 2==0:
            print(i)

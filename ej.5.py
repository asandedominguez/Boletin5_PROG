n = int(input("Dime un número: "))
r = int(input("Dime el rango: "))
for i in range (1,r +1):
     rest = i * (i+1)//2
     print(i, "-", rest)

b = int(input("Dame la base: "))
a = int(input("Dame la altura: "))
if a and b >= 0:
    result = b*a
    print("El área es:",result)
elif b and a <= 0:
    while b and a<= 0:
        pregunta1 = int(input("Dame una base positiva: "))
        pregunta2 = int(input("Dame la altura positiva: "))
        if pregunta1 >=0 and pregunta2 >=0:
            result = pregunta1*pregunta2
            print("El área es:",result)
            break
elif b <= 0:
    while b <= 0 and a >=0:
        pregunta1 = int(input("Dame una base positiva: "))
        if pregunta1 >=0:
            result = pregunta1*a
            print("El área es:",result)
            break
elif a <= 0:
    while a <= 0 and b >=0:
        pregunta2 = int(input("Dame una altura positiva: "))
        if pregunta2 >=0:
            result= b*pregunta2
            print("El área es:",result)
            break
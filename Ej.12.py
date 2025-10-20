n = 1
i = 0
t = 0
sueld = 1
while n > 0:
    sueld = int(input("Cuanto cobras: "))
    if sueld >= 1000 and sueld <= 1750:
        i = i + 1
        print("Cobran entre 1000€ y 1750€ un total de:",i,"tabajadores")
    if sueld < 0 or sueld > 1750:
        print("ERROR")
    elif sueld == 0:
        break
    if sueld <= 1000 and sueld > 0:
        t = t + 1
        calc = (t*100)/(i+1)
        print("El porcentaje de los que cobra menos de 1000€ es del",calc,"%")
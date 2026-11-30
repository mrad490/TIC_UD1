#Mark Radnaev
animales = ["Perro", "Gato", "Loro", "Caballo", "Panda", "Pez"]

cont = 0
num4 = 0
for i in range(6):
    if len(animales[cont]) <= 4:
        num4 = num4+1

    cont = cont +1

print("Hay ", num4 ," nombres con un número de cáracteres mayor que 4")
    
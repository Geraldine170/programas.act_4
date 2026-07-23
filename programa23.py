#Programa 11: Generar secuencia de cuadrados
n = int(input("¿Cuántos números al cuadrado desea generar?: "))
i = 1

if n <= 0:
    print("Por favor ingrese un número entero mayor a 0.")
else:
    print("Secuencia de cuadrados:")
    while True:
        print(f"{i}^2 = {i**2}")
        i += 1
        if i > n:
            break
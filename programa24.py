#Programa 12: Generar secuencia aritmética
inicio = int(input("Valor inicial (a1): "))
diferencia = int(input("Diferencia común (d): "))
terminos = int(input("Cantidad de términos a generar: "))

if terminos <= 0:
    print("La cantidad de términos debe ser mayor a 0.")
else:
    actual = inicio
    contador = 1
    print("\nSecuencia Aritmética:")
    while True:
        print(actual, end=" ")
        actual += diferencia
        contador += 1
        if contador > terminos:
            break
    print()
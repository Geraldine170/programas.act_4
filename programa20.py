#Programa 8: Media de números positivos
suma = 0
contador = 0

print("Cálculo de media. Ingrese un número negativo para finalizar.")

while True:
    numero = float(input("Ingrese un número: "))
    if numero < 0:
        break
    suma += numero
    contador += 1

if contador > 0:
    media = suma / contador
    print(f"\nLa media de los {contador} números positivos ingresados es: {media:.2f}")
else:
    print("\nNo se ingresaron números positivos.")
#Programa 9: Calculadora básica con menú
while True:
    print("\n--- CALCULADORA BÁSICA ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    
    opcion = input("Seleccione una opción (1-5): ")
    
    if opcion == '5':
        print("¡Hasta luego!")
        break
        
    if opcion in ('1', '2', '3', '4'):
        n1 = float(input("Ingrese el primer número: "))
        n2 = float(input("Ingrese el segundo número: "))
        
        if opcion == '1':
            print(f"Resultado: {n1} + {n2} = {n1 + n2}")
        elif opcion == '2':
            print(f"Resultado: {n1} - {n2} = {n1 - n2}")
        elif opcion == '3':
            print(f"Resultado: {n1} * {n2} = {n1 * n2}")
        elif opcion == '4':
            if n2 != 0:
                print(f"Resultado: {n1} / {n2} = {n1 / n2}")
            else:
                print("Error: No se puede dividir entre cero.")
    else:
        print("Opción no válida. Intente de nuevo.")
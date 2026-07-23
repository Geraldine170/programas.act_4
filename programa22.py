#Programa 10: Contador de números impares
limite = int(input("Ingrese el número límite para mostrar impares: "))
i = 1

if limite < 1:
    print("El límite debe ser mayor o igual a 1.")
else:
    print(f"Números impares del 1 al {limite}:")
    while True:
        if i % 2 != 0:
            print(i, end=" ")
        i += 1
        if i > limite:
            break
    print()
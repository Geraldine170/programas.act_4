#Programa 2: Conteo de números (mayores, menores, iguales a cero)
def programa_conteo():
    print("--- 2. CONTEO DE NÚMEROS ---")
    n = int(input("¿Cuántos números deseas ingresar?: "))
    
    mayores = 0
    menores = 0
    iguales = 0

    for i in range(n):
        num = float(input(f"Número {i+1}: "))
        if num > 0:
            mayores += 1
        elif num < 0:
            menores += 1
        else:
            iguales += 1

    print(f"\nResultados:")
    print(f"Mayores a cero: {mayores}")
    print(f"Menores a cero: {menores}")
    print(f"Iguales a cero: {iguales}\n")

if __name__ == "__main__":
    programa_conteo()
#Programa 1: Factorial de un número
def programa_factorial():
    print("--- 1. FACTORIAL DE UN NÚMERO ---")
    num = int(input("Ingresa un número entero no negativo: "))
    
    if num < 0:
        print("El factorial no está definido para números negativos.")
        return

    factorial = 1
    for i in range(1, num + 1):
        factorial *= i
        
    print(f"El factorial de {num} es: {factorial}\n")

if __name__ == "__main__":
    programa_factorial()
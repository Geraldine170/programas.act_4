#Programa 5: Contador de dígitos
def programa_contador_digitos():
    print("--- 5. CONTADOR DE DÍGITOS ---")
    num = int(input("Ingresa un número entero: "))
    temp = abs(num)
    
    if temp == 0:
        contador = 1
    else:
        contador = 0
        while temp > 0:
            temp //= 10
            contador += 1
            
    print(f"El número {num} tiene {contador} dígito(s).\n")

if __name__ == "__main__":
    programa_contador_digitos()
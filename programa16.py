#Programa 4: Números divisibles por 3 y 5 (1-100)
def programa_divisibles():
    print("--- 4. NÚMEROS DIVISIBLES POR 3 Y 5 (1-100) ---")
    print("Números entre 1 y 100 divisibles entre 3 y 5 al mismo tiempo:")
    
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print(i, end=" ")
    print("\n")

if __name__ == "__main__":
    programa_divisibles()
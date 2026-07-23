#Programa 6: Adivinar el número (aleatorio 1-100)
import random

def programa_adivinar():
    print("--- 6. ADIVINAR EL NÚMERO (1-100) ---")
    secreto = random.randint(1, 100)
    intentos = 0
    
    while True:
        intento = int(input("Adivina el número (1-100): "))
        intentos += 1
        
        if intento < secreto:
            print("Más alto ↑")
        elif intento > secreto:
            print("Más bajo ↓")
        else:
            print(f"¡Correcto! Adivinaste el número en {intentos} intentos.\n")
            break

if __name__ == "__main__":
    programa_adivinar()
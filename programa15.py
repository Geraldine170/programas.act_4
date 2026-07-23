#Programa 3:Contar letras 'a' en una palabra
def programa_contar_a():
    print("--- 3. CONTAR LETRAS 'A' ---")
    palabra = input("Ingresa una palabra o frase: ")
    
    contador = 0
    for letra in palabra.lower():
        if letra in ['a', 'á']:
            contador += 1
            
    print(f"La letra 'a' aparece {contador} veces.\n")

if __name__ == "__main__":
    programa_contar_a()
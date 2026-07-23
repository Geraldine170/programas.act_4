#Programa 7: Vocales o consonantes (termina con espacio)
def programa_clasificar_caracteres():
    print("--- 7. VOCALES O CONSONANTES ---")
    print("Ingresa caracteres uno por uno. Presiona 'Espacio' y Enter para terminar.\n")
    
    vocales = 0
    consonantes = 0
    
    while True:
        entrada = input("Ingresa un carácter: ")
        
        if entrada == " ":
            break
            
        if len(entrada) == 1 and entrada.isalpha():
            char = entrada.lower()
            if char in "aeiouáéíóú":
                vocales += 1
            else:
                consonantes += 1
        else:
            print("Por favor, ingresa solo una letra individual.")
            
    print(f"\nResumen:")
    print(f"Vocales ingresadas: {vocales}")
    print(f"Consonantes ingresadas: {consonantes}\n")

if __name__ == "__main__":
    programa_clasificar_caracteres()
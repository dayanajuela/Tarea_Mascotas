# Tarea de TI - Enfoque Estructurado Tradicional
# Registro individual de una mascota por teclado

def capturar_datos():
    print("=== INGRESO DE DATOS DE LA MASCOTA ===")
    nom = input("Nombre del animalito: ")
    tipo = input("¿Qué especie es? (Perro, Gato, etc.): ")
    
    # Validamos que la edad sea un número entero
    while True:
        try:
            edad_mascota = int(input("Edad actual (en años): "))
            break
        except ValueError:
            print("Error: Por favor ingresa un número entero.")
            
    return nom, tipo, edad_mascota

def imprimir_reporte(n, t, e):
    print("\n-------------------------------------")
    print("        FICHA DE REGISTRO            ")
    print("-------------------------------------")
    print(f"-> Nombre asignado: {n}")
    print(f"-> Especie/Tipo:    {t}")
    print(f"-> Edad calculada:  {e} años")
    print("-------------------------------------")

def main():
    # Llamamos a las funciones en orden
    nombre, especie, edad = capturar_datos()
    imprimir_reporte(nombre, especie, edad)

if __name__ == "__main__":
    main()
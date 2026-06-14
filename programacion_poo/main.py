# Archivo ejecutable para instanciar los objetos de la clase Mascota
from mascota import Mascota

def main():
    print("=== CONTROL DE MASCOTAS DESDE POO ===\n")
    
    # Creamos dos instancias u objetos diferentes (Kiara y Gary)
    animal1 = Mascota("Kiara", "Perro", 3)
    animal2 = Mascota("Gary", "Gato", 2)
    
    # Probamos los métodos con el primer objeto
    print("[Evaluando Primer Objeto]")
    animal1.mostrar_informacion()
    animal1.hacer_sonido()
    
    print("." * 45) # Separador visual sencillo
    
    # Probamos los métodos con el segundo objeto
    print("[Evaluando Segundo Objeto]")
    animal2.mostrar_informacion()
    animal2.hacer_sonido()

if __name__ == "__main__":
    main()
    
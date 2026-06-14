# Clase base para el enfoque orientado a objetos

class Mascota:
    # Constructor para inicializar los atributos exigidos
    def __init__(self, nombre_m, especie_m, edad_m):
        self.nombre = nombre_m
        self.especie = especie_m
        self.edad = edad_m

    # Método para mostrar la información del objeto
    def mostrar_informacion(self):
        print(f"Registro -> Mascota: {self.nombre} | Tipo: {self.especie} | Tiempo: {self.edad} años")

    # Método para simular el comportamiento o sonido
    def hacer_sonido(self):
        buscar_especie = self.especie.lower()
        if "perro" in buscar_especie:
            print(f"{self.nombre} está ladrando: ¡Guau, guau!")
        elif "gato" in buscar_especie:
            print(f"{self.nombre} está maullando: ¡Miau, miau!")
        else:
            print(f"{self.nombre} emite el sonido normal de su especie.")
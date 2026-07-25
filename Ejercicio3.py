class Profesor:
    """Clase Padre"""
    def __init__(self, nombre):
        self.nombre = nombre

    def imprimir_datos(self):
        # Método que será sobrescrito (overridden) en la clase hija
        print(f"Tipo: Profesor General | Nombre: {self.nombre}")


class ProfesorTitular(Profesor):
    """Clase Hija que hereda de Profesor"""
    def __init__(self, nombre, area_investigacion):
        # Llama al constructor de la clase padre
        super().__init__(nombre)
        self.area_investigacion = area_investigacion

    def imprimir_datos(self):
        # Sobrescritura del método: este es el corazón del polimorfismo
        print(f"Tipo: Profesor Titular | Nombre: {self.nombre} | Área: {self.area_investigacion}")


def main():
    print("--- DEMOSTRACIÓN DE POLIMORFISMO ---")
    
    # 1. Instanciamos un objeto de la clase padre
    profesor_1 = Profesor("Carlos Gómez")
    
    # 2. Instanciamos un objeto de la clase hija
    profesor_2 = ProfesorTitular("Dra. Ana López", "Inteligencia Artificial")
    
    # 3. Agrupamos los objetos en una estructura común 
    # (Simulando una variable de referencia genérica)
    lista_docentes = [profesor_1, profesor_2]
    
    # 4. Iteramos y llamamos al MISMO método para ambos objetos.
    # El polimorfismo garantiza que cada uno ejecute su propia versión.
    for docente in lista_docentes:
        docente.imprimir_datos()

if __name__ == "__main__":
    main()
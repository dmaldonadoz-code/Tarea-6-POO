class Profesor:
    """Clase Padre"""
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar_rol(self):
        # Método original en la clase padre
        print(f"[{self.nombre}] Rol general: Docente asignado a la institución.")

class ProfesorTitular(Profesor):
    """Clase Hija"""
    def __init__(self, nombre, facultad):
        super().__init__(nombre)
        self.facultad = facultad

    def mostrar_rol(self):
        # REDEFINICIÓN DEL MÉTODO (Método polimórfico)
        # Tiene exactamente el mismo nombre que el de la clase padre
        print(f"[{self.nombre}] Rol específico: Profesor Titular con plaza fija en la facultad de {self.facultad}.")

def invocar_metodo(docente):
    """
    Función que demuestra el polimorfismo. 
    Recibe un objeto y llama al método 'mostrar_rol()'. 
    No importa de qué clase específica sea el objeto, Python 
    resolverá cuál método ejecutar en tiempo de ejecución.
    """
    docente.mostrar_rol()

def main():
    print("--- INVOCACIÓN DE MÉTODOS POLIMÓRFICOS ---\n")
    
    # 1. Instanciamos los objetos
    profesor_general = Profesor("Luis Ramírez")
    profesor_titular = ProfesorTitular("Dra. Carmen Silva", "Ciencias Exactas")
    
    # 2. Invocamos el método a través de una función común
    print("Ejecutando método en el objeto Padre:")
    invocar_metodo(profesor_general)
    
    print("\nEjecutando método en el objeto Hija:")
    invocar_metodo(profesor_titular)

if __name__ == "__main__":
    main()
class ArticuloCientifico:
    # 1. Primer constructor (Constructor base en Python): 
    # Inicializa solo título (nombre) y autor.
    def __init__(self, nombre, autor):
        self.nombre = nombre
        self.autor = autor
        # Inicializamos los demás atributos por defecto vacíos
        self.palabras_claves = []
        self.publicacion = "No especificada"
        self.anio = 0
        self.resumen = "Sin resumen"

    # 2. Segundo constructor (Constructor alternativo):
    # Debe invocar al primer constructor.
    @classmethod
    def constructor_con_detalles(cls, nombre, autor, palabras_claves, publicacion, anio):
        # cls(nombre, autor) invoca al __init__ (equivalente a this(nombre, autor) en Java)
        articulo = cls(nombre, autor)
        articulo.palabras_claves = palabras_claves
        articulo.publicacion = publicacion
        articulo.anio = anio
        return articulo

    # 3. Tercer constructor (Constructor alternativo):
    # Debe invocar al segundo constructor.
    @classmethod
    def constructor_completo(cls, nombre, autor, palabras_claves, publicacion, anio, resumen):
        # Invoca al segundo constructor (equivalente al this(...) encadenado)
        articulo = cls.constructor_con_detalles(nombre, autor, palabras_claves, publicacion, anio)
        articulo.resumen = resumen
        return articulo

    def imprimir_atributos(self):
        print("=" * 50)
        print("       DATOS DEL ARTÍCULO CIENTÍFICO")
        print("=" * 50)
        print(f"Título:       {self.nombre}")
        print(f"Autor:        {self.autor}")
        print(f"Palabras clv: {', '.join(self.palabras_claves) if self.palabras_claves else 'N/A'}")
        print(f"Publicación:  {self.publicacion}")
        print(f"Año:          {self.anio}")
        print("-" * 50)
        print(f"Resumen: \n{self.resumen}")
        print("=" * 50)

def main():
    # Definimos los datos del artículo
    claves = ["Inteligencia Artificial", "Redes Neuronales", "Python"]
    
    # Utilizamos el TERCER constructor para instanciar el objeto
    mi_articulo = ArticuloCientifico.constructor_completo(
        nombre="Avances en Inteligencia Artificial Generativa",
        autor="Dra. Elena Martínez",
        palabras_claves=claves,
        publicacion="Revista Latinoamericana de Computación",
        anio=2024,
        resumen="Este artículo analiza el impacto de los LLMs (Grandes Modelos de Lenguaje) en el desarrollo de software moderno, presentando casos de estudio y métricas de productividad."
    )
    
    # Imprimimos los valores de sus atributos
    mi_articulo.imprimir_atributos()

if __name__ == "__main__":
    main()
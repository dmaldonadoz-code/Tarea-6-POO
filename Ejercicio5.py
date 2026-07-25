from abc import ABC, abstractmethod


class Animal(ABC):
    """Clase raíz abstracta de la jerarquía taxonómica."""

    def __init__(self, sonido: str, alimentos: str, habitat: str, nombre_cientifico: str):
        self.sonido = sonido
        self.alimentos = alimentos
        self.habitat = habitat
        self.nombre_cientifico = nombre_cientifico

    @abstractmethod
    def get_nombre_cientifico(self) -> str:
        pass

    @abstractmethod
    def get_sonido(self) -> str:
        pass

    @abstractmethod
    def get_alimentos(self) -> str:
        pass

    @abstractmethod
    def get_habitat(self) -> str:
        pass

    def __str__(self):
        return (f"{self.__class__.__name__} -> "
                f"Nombre científico: {self.get_nombre_cientifico()}, "
                f"Sonido: {self.get_sonido()}, "
                f"Alimentación: {self.get_alimentos()}, "
                f"Hábitat: {self.get_habitat()}")


class Canido(Animal):
    """Subclase abstracta intermedia para los cánidos."""

    @abstractmethod
    def get_nombre_cientifico(self) -> str:
        pass

    def get_sonido(self) -> str:
        return self.sonido

    def get_alimentos(self) -> str:
        return self.alimentos

    def get_habitat(self) -> str:
        return self.habitat


class Felino(Animal):
    """Subclase abstracta intermedia para los felinos."""

    @abstractmethod
    def get_nombre_cientifico(self) -> str:
        pass

    def get_sonido(self) -> str:
        return self.sonido

    def get_alimentos(self) -> str:
        return self.alimentos

    def get_habitat(self) -> str:
        return self.habitat


class Perro(Canido):
    def __init__(self):
        super().__init__(sonido="Ladrido", alimentos="Carnívora",
                          habitat="Doméstico", nombre_cientifico="Canis lupus familiaris")

    def get_nombre_cientifico(self) -> str:
        return self.nombre_cientifico


class Lobo(Canido):
    def __init__(self):
        super().__init__(sonido="Aullido", alimentos="Carnívora",
                          habitat="Bosque", nombre_cientifico="Canis lupus")

    def get_nombre_cientifico(self) -> str:
        return self.nombre_cientifico


class Leon(Felino):
    def __init__(self):
        super().__init__(sonido="Rugido", alimentos="Carnívora",
                          habitat="Pradera", nombre_cientifico="Panthera leo")

    def get_nombre_cientifico(self) -> str:
        return self.nombre_cientifico


class Gato(Felino):
    def __init__(self):
        super().__init__(sonido="Maullido", alimentos="Ratones",
                          habitat="Doméstico", nombre_cientifico="Felis silvestris catus")

    def get_nombre_cientifico(self) -> str:
        return self.nombre_cientifico


def main():
    animales = [Perro(), Lobo(), Leon(), Gato()]

    print("Jerarquía de clases de animales\n" + "-" * 60)
    for animal in animales:
        print(animal)


if __name__ == "__main__":
    main()
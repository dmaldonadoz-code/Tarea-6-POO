class Producto:
    """Clase para representar cada parte del pedido (platos, bebidas, postres)"""
    def __init__(self, nombre, valor):
        self.nombre = nombre
        self.valor = valor

class Pedido:
    """Clase que maneja la lógica del pedido y la 'sobrecarga' de métodos"""
    
    # En Python simulamos la sobrecarga de métodos asignando 'None' 
    # como valor por defecto a los parámetros opcionales.
    def calcular_total(self, primer_plato, bebida, segundo_plato=None, postre=None):
        # El primer plato y la bebida son obligatorios en todas las combinaciones
        total = primer_plato.valor + bebida.valor
        
        # Si se incluye un segundo plato, se suma al total
        if segundo_plato is not None:
            total += segundo_plato.valor
            
        # Si se incluye un postre, se suma al total
        if postre is not None:
            total += postre.valor
            
        return total

def main():
    # 1. Definimos los productos del menú con su nombre y valor
    sopa = Producto("Sopa de Verduras", 12.50)
    carne = Producto("Filete Mignon", 35.00)
    jugo = Producto("Jugo de Naranja", 5.00)
    helado = Producto("Helado de Vainilla", 7.50)
    
    # 2. Instanciamos la clase Pedido
    mi_pedido = Pedido()
    
    print("--- CÁLCULO DE PEDIDOS ---")
    
    # Caso 1: Un primer plato y una bebida
    total_pedido_1 = mi_pedido.calcular_total(primer_plato=sopa, bebida=jugo)
    print(f"Pedido 1 (Primer plato + Bebida): ${total_pedido_1:.2f}")
    
    # Caso 2: Un primer plato, un segundo plato y una bebida
    total_pedido_2 = mi_pedido.calcular_total(primer_plato=sopa, bebida=jugo, segundo_plato=carne)
    print(f"Pedido 2 (Primer plato + Segundo plato + Bebida): ${total_pedido_2:.2f}")
    
    # Caso 3: Un primer plato, un segundo plato, una bebida y un postre
    total_pedido_3 = mi_pedido.calcular_total(primer_plato=sopa, bebida=jugo, segundo_plato=carne, postre=helado)
    print(f"Pedido 3 (Primer plato + Segundo plato + Bebida + Postre): ${total_pedido_3:.2f}")

if __name__ == "__main__":
    main()
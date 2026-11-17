from src.modelo.enums import EstadoCasilla
class Casilla:
    
    """
    Representa una celda individual dentro del tablero del Buscaminas.
    Maneja sus propias coordenadas, su contenido (mina o número) y su estado visual.
    Atributos de instancia.
    """
    
    def __init__(self, fila: int, columna: int):
        # Atributos de posición (útiles para la interfaz y la expansión)
        self.fila: int = fila
        self.columna: int = columna
        
        # Atributos de contenido
        self.tiene_mina: bool = False
        self.minas_vecinas: int = 0
        
        # Estado inicial obligatorio
        self.estado: EstadoCasilla = EstadoCasilla.CUBIERTA

    def descubrir(self):
        if self.estado == EstadoCasilla.CUBIERTA:
            self.estado = EstadoCasilla.DESCUBIERTA

if __name__ == '__main__':
    print("--- Iniciando pruebas rapidas de Casilla ---")
    
    mi_casilla = Casilla(2, 4)
    print(f"Coordenadas fil,col: {mi_casilla.fila}, {mi_casilla.columna}")
    print(f"Estado inicial: {mi_casilla.estado}")
    
    mi_casilla.descubrir()
    print(f"Estado tras descubrir(): {mi_casilla.estado}")
    
    mi_casilla.descubrir()
    print(f"Estado tras doble descubrir(): {mi_casilla.estado}")
    
    print("--- Fin de las pruebas ---")

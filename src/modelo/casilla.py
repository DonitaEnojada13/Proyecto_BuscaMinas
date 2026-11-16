from enum import Enum

class EstadoCasilla(Enum):
    """
    Empezaremos definiendo los tres estados estrictos posibles en los que puede estar una casilla.
    """
    CUBIERTA = 1
    DESCUBIERTA = 2
    CON_BANDERA = 3


class Casilla:
    """
    Representa una celda individual dentro del tablero del Buscaminas.
    Maneja sus propias coordenadas, su contenido (mina o número) y su estado visual.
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
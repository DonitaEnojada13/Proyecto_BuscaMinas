import random
from typing import List
from enum import Enum
from .casilla import Casilla, EstadoCasilla

class Dificultad(Enum):
    """Niveles de dificultad estándar del Buscaminas."""
    FACIL = 1
    MEDIO = 2
    DIFICIL = 3

class EstadoPartida(Enum):
    """Controla el flujo general del juego."""
    EN_CURSO = 1
    GANADA = 2
    PERDIDA = 3

class Tablero:
    """
    Aqui definimos el motor matemático del juego. Maneja la matriz de casillas, 
    la distribución de minas y la lógica de expansión (la liberar a los vecinos).
    """
    
    def __init__(self, filas: int, columnas: int, minas_totales: int):
        self.filas: int = filas
        self.columnas: int = columnas
        self.minas_totales: int = minas_totales
        self.estado_actual: EstadoPartida = EstadoPartida.EN_CURSO
        
        # Generar la matriz bidimensional de objetos Casilla
        self.casillas: List[List[Casilla]] = self._crear_matriz_vacia()
        
    def _crear_matriz_vacia(self) -> List[List[Casilla]]:
        """
        Se crea la cuadrícula inicial de acceso directo ya que usamos listas de listas por lo que tenemos O(1).
        Llena la matriz con objetos Casilla vírgenes (sin minas).
        """
        matriz = []
        for f in range(self.filas):
            fila_actual = []
            for c in range(self.columnas):
                fila_actual.append(Casilla(f, c))
            matriz.append(fila_actual)
        return matriz

    def generar_minas(self) -> None:
        """Esto nos ayudara a colocar las minas al azar asegurando que no se repitan en la misma coordenada."""
        pass

    def calcular_vecinos(self) -> None:
        """Recorre el tablero para asignarle a cada casilla el número de minas a su alrededor."""
        pass

    def abrir_casilla(self, fila: int, columna: int) -> None:
        """Ejecuta la expansión en cascada si la casilla está vacía (cuando el vecino tambien está vacío alrededor)."""
        pass

    def poner_bandera(self, fila: int, columna: int) -> None:
        """Alterna el estado de la casilla entre CUBIERTA y CON_BANDERA."""
        pass

    def verificar_tablero(self) -> EstadoPartida:
        """Evalúa si el jugador pisó una mina o si ya despejó todas las casillas seguras."""
        pass
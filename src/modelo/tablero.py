import random
from typing import List
# Importamos los Enums desde el nuevo archivo neutral para evitar problemas de acoplamiento 
from src.modelo.enums import Dificultad, EstadoPartida, EstadoCasilla
from src.modelo.casilla import Casilla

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

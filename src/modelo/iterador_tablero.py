from collections.abc import Iterator
from typing import TYPE_CHECKING

from src.modelo.casilla import Casilla

if TYPE_CHECKING:
    from src.modelo.tablero import Tablero


#Clase que hereda de una clase abstracta
class IteradorTablero(Iterator[Casilla]):
    
    def __init__ (self, tablero: "Tablero"):

        if tablero is None:
            raise ValueError("El iterador requiere una instancia valida de Tablero")

        self._tablero = tablero
        self._fila = 0
        self._columna = 0

    def has_next(self) -> bool:
        return self._fila < self._tablero.filas

    def __next__(self) -> Casilla:

        if not self.has_next():
            raise StopIteration

        casilla_actual = self._tablero.casillas[self._fila][self._columna]
        self._columna += 1
        
        if self._columna >= self._tablero.columnas:

            self._columna = 0
            self._fila += 1

        return casilla_actual
    
        

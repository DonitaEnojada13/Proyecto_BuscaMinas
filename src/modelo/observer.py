"""
Patrón Observer para el Buscaminas (adaptado de la
presentación de patrones de diseño de Galaviz, pág. 169).

Nota: el patrón Observer usualmente lleva métodos adicionales
como "removeObserver", pero como no las necesitamos, no se agregan :D.
"""

from abc import ABC, abstractmethod
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from src.modelo.tablero import Tablero


class TableroObserver(ABC):
    #Interfaz abstracta para observadores de cambios en un tablero.

    @abstractmethod
    def doUpdate(self, tablero: "Tablero") -> None: 
        #Recibe la notificación cuando cambia el estado del tablero.
        pass


class TableroSubject:
    #Sujeto observable que registra observadores y notifica cambios.

    def __init__(self) -> None:
        self._observers: List[TableroObserver] = []

    def addObserver(self, observer: TableroObserver) -> None:
        #Registra un observador si aún no está en la lista.
        if observer not in self._observers:
            self._observers.append(observer)

    def doNotify(self) -> None:
        #Notifica a todos los observadores registrados.
        for observer in list(self._observers):
            observer.doUpdate(self)  # type: ignore[arg-type]
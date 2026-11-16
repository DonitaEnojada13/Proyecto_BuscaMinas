# src/modelo/enums.py
from enum import Enum

class EstadoCasilla(Enum):
    """Estados estrictos posibles de una casilla."""
    CUBIERTA = 1
    DESCUBIERTA = 2
    CON_BANDERA = 3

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
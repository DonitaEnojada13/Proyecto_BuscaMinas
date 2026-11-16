from src.modelo.tablero import Tablero
from src.modelo.enums import Dificultad

class TableroFactory:
    """
    Fábrica para construir los tableros del Buscaminas.
    Aplica el patrón de diseño Factory para encapsular la configuración
    de las dimensiones y cantidad de minas dictadas por las reglas.
    """
    
    @staticmethod
    def crear_tablero(nivel: Dificultad) -> Tablero:
        """
        Devuelve un objeto Tablero configurado según el nivel elegido.
        """
        if nivel == Dificultad.FACIL:
            return Tablero(filas=9, columnas=9, minas_totales=10)
            
        elif nivel == Dificultad.MEDIO:
            return Tablero(filas=16, columnas=16, minas_totales=40)
            
        elif nivel == Dificultad.DIFICIL:
            return Tablero(filas=16, columnas=30, minas_totales=99)
            
        else:
            raise ValueError("Nivel de dificultad no soportado.")
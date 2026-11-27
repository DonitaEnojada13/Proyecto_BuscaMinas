import random
from typing import List
from collections.abc import Iterable, Iterator
from src.modelo.iterador_tablero import IteradorTablero
from src.modelo.enums import EstadoPartida, EstadoCasilla
from src.modelo.casilla import Casilla
from src.modelo.observer import TableroSubject #Mod. para adaptar Observer

class Tablero(Iterable[Casilla], TableroSubject):
    """
    Motor matemático del juego. Maneja la matriz de casillas,
    la distribución de minas y la lógica de expansión de vecinos.
    """

    def __init__(self, filas: int, columnas: int, minas_totales: int):

        # Guarda para negativos
        if filas <= 0 or columnas <= 0:
            raise ValueError("Dimensiones invalidas del tablero")
        # Guarda para minas
        if minas_totales <= 0 or minas_totales >= filas * columnas:
            raise ValueError("Numero incorrecto de minas")
        
        self.filas: int = filas
        self.columnas: int = columnas
        self.minas_totales: int = minas_totales
        self.estado_actual: EstadoPartida = EstadoPartida.EN_CURSO

        # Matriz bidimensional de objetos Casilla con acceso directo O(1)
        self.casillas: List[List[Casilla]] = self._crear_matriz_vacia()

        TableroSubject.__init__(self) #Mod. para adaptar Observer

    def __iter__(self) -> Iterator[Casilla]:
        return IteradorTablero(self)

    
    def _crear_matriz_vacia(self) -> List[List[Casilla]]:
        """
        Crea la cuadrícula inicial llena de objetos Casilla sin minas.
        """
        matriz = []
        for f in range(self.filas):
            fila_actual = []
            for c in range(self.columnas):
                fila_actual.append(Casilla(f, c))
            matriz.append(fila_actual)
        return matriz

    def generar_minas(self) -> None:
        """
        Coloca las minas al azar asegurando que no se repitan en la misma coordenada.
        Usa random.sample para evitar ciclos infinitos y garantizar eficiencia O(N).
        """
        # Verificamos que no haya minas para no aumentarlas
        if any(casilla.tiene_mina for casilla in self):
            return
        
        casillas_con_mina = random.sample(list(self), self.minas_totales)

        for casilla in casillas_con_mina:
            casilla.poner_mina()
        
    def calcular_vecinos(self) -> None:
        """
        Recorre el tablero para asignarle a cada casilla segura el número
        de minas a su alrededor, respetando los límites de la matriz.
        """
        direcciones = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1),
        ]

        for casilla_actual in self:
            if casilla_actual.tiene_mina:
                continue
            
            casilla_actual.minas_vecinas = 0

            for df, dc in direcciones:
                vecino_f = casilla_actual.fila + df
                vecino_c = casilla_actual.columna + dc

                if 0 <= vecino_f < self.filas and 0 <= vecino_c < self.columnas:
                    if self.casillas[vecino_f][vecino_c].tiene_mina:
                        casilla_actual.actualizar_minas()
                
    def abrir_casilla(self, fila: int, columna: int) -> None:
        """
        Descubre la casilla indicada. Si no tiene minas vecinas, ejecuta
        la expansión en cascada con una pila (stack) para evitar errores
        de límite de recursión en tableros grandes.
        """
        if self.estado_actual != EstadoPartida.EN_CURSO:
            return
        
        if not (0 <= fila < self.filas and 0 <= columna < self.columnas):
            raise IndexError(f"Coordenadas ({fila}, {columna}) fuera de los limites del tablero")
        
        casilla = self.casillas[fila][columna]

        if casilla.estado != EstadoCasilla.CUBIERTA:
            return

        casilla.descubrir()

        if casilla.tiene_mina:
            self.estado_actual = EstadoPartida.PERDIDA
            self.doNotify() #Mod. para adaptar Observer
            return

        if casilla.minas_vecinas == 0:
            pila = [(fila, columna)]
            direcciones = [
                (-1, -1), (-1, 0), (-1, 1),
                (0, -1),           (0, 1),
                (1, -1),  (1, 0),  (1, 1),
            ]

            while pila:
                f, c = pila.pop()
                for df, dc in direcciones:
                    vf, vc = f + df, c + dc

                    if 0 <= vf < self.filas and 0 <= vc < self.columnas:
                        vecino = self.casillas[vf][vc]

                        if vecino.estado == EstadoCasilla.CUBIERTA and not vecino.tiene_mina:
                            vecino.descubrir()

                            if vecino.minas_vecinas == 0:
                                pila.append((vf, vc))

        self.verificar_tablero()
        self.doNotify() #Mod. para adaptar Observer

    def poner_bandera(self, fila: int, columna: int) -> None:
        """Alterna el estado de la casilla entre CUBIERTA y CON_BANDERA."""
        if not (0 <= fila < self.filas and 0 <= columna < self.columnas):
            raise IndexError(f"Coordenadas ({fila}, {columna}) fuera de los limites del tablero")
        
        if self.estado_actual != EstadoPartida.EN_CURSO:
            return
        
        self.casillas[fila][columna].cambiar_bandera()
        self.doNotify() #Mod. para adaptar Observer

    def verificar_tablero(self) -> EstadoPartida:
        """
        Evalúa si el jugador pisó una mina o si ya despejó todas las casillas seguras.
        """
        if self.estado_actual == EstadoPartida.PERDIDA:
            return self.estado_actual

        casillas_seguras_totales = (self.filas * self.columnas) - self.minas_totales
        casillas_seguras_descubiertas = 0

        for casilla in self:
            if not casilla.tiene_mina and casilla.estado == EstadoCasilla.DESCUBIERTA:
                casillas_seguras_descubiertas += 1
        
        if casillas_seguras_descubiertas == casillas_seguras_totales:
            self.estado_actual = EstadoPartida.GANADA

        return self.estado_actual

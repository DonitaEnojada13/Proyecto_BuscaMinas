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

    def generar_minas(self) -> None:
        """
        Este metodo coloca las minas al azar asegurando que no se repitan en la misma coordenada.
        Usa random.sample para evitar ciclos infinitos y garantizar eficiencia O(N).
        """
        # 1. Creamos una lista con todas las coordenadas posibles (fila, columna)
        todas_las_coordenadas = [(f, c) for f in range(self.filas) for c in range(self.columnas)]
        
        # 2. Elegimos al azar la cantidad exacta de minas de jalón (sin reemplazo)
        coordenadas_minas = random.sample(todas_las_coordenadas, self.minas_totales)
        
        # 3. Plantamos las minas en la matriz
        for f, c in coordenadas_minas:
            self.casillas[f][c].tiene_mina = True

    def calcular_vecinos(self) -> None:
        """
        Recorre el tablero para asignarle a cada casilla segura el número 
        de minas a su alrededor, manejando los límites de la matriz.
        """
        # Las 8 direcciones posibles alrededor de una casilla (diagonales incluidas)
        direcciones = [(-1, -1), (-1, 0), (-1, 1),
                       (0, -1),           (0, 1),
                       (1, -1),  (1, 0),  (1, 1)]
        
        for f in range(self.filas):
            for c in range(self.columnas):
                casilla_actual = self.casillas[f][c]
                
                # Si la casilla es una mina, no necesita contar vecinos
                if casilla_actual.tiene_mina:
                    continue
                    
                minas_cercanas = 0
                
                # Revisamos a los vecinos
                for df, dc in direcciones:
                    vecino_f = f + df
                    vecino_c = c + dc
                    
                    # CASO LÍMITE: Verificamos que el vecino no se salga de la matriz
                    if 0 <= vecino_f < self.filas and 0 <= vecino_c < self.columnas:
                        if self.casillas[vecino_f][vecino_c].tiene_mina:
                            minas_cercanas += 1
                            
                casilla_actual.minas_vecinas = minas_cercanas
                
                
     def abrir_casilla(self, fila: int, columna: int) -> None:
        """
        Descubre la casilla indicada y si no tiene minas vecinas, ejecuta 
        la expansión en cascada utilizando una pila (stack) para evitar 
        errores de límite de recursión (StackOverflow) en tableros grandes.
        """
        # 1. Validación de seguridad (Robustez)
        if not (0 <= fila < self.filas and 0 <= columna < self.columnas):
            return

        casilla = self.casillas[fila][columna]

        # Solo podemos abrir casillas que estén cubiertas
        if casilla.estado != EstadoCasilla.CUBIERTA:
            return

        # 2. Descubrimos la casilla
        casilla.estado = EstadoCasilla.DESCUBIERTA

        # 3. Si tocamos mina, perdimos el juego
        if casilla.tiene_mina:
            self.estado_actual = EstadoPartida.PERDIDA
            return

        # 4. Expansión en cascada (Iterativa con Pila)
        if casilla.minas_vecinas == 0:
            pila = [(fila, columna)]
            direcciones = [(-1, -1), (-1, 0), (-1, 1),
                           (0, -1),           (0, 1),
                           (1, -1),  (1, 0),  (1, 1)]
                           
            while pila:
                f, c = pila.pop()
                for df, dc in direcciones:
                    vf, vc = f + df, c + dc
                    
                    # Validamos límites del vecino
                    if 0 <= vf < self.filas and 0 <= vc < self.columnas:
                        vecino = self.casillas[vf][vc]
                        
                        # Solo abrimos si está cubierta y es segura
                        if vecino.estado == EstadoCasilla.CUBIERTA and not vecino.tiene_mina:
                            vecino.estado = EstadoCasilla.DESCUBIERTA
                            
                            # Si este vecino tampoco tiene minas, lo agregamos a la pila para seguir expandiendo
                            if vecino.minas_vecinas == 0:
                                pila.append((vf, vc))

    def poner_bandera(self, fila: int, columna: int) -> None:
        """Alterna el estado de la casilla entre CUBIERTA y CON_BANDERA."""
        if not (0 <= fila < self.filas and 0 <= columna < self.columnas):
            return
            
        casilla = self.casillas[fila][columna]
        
        if casilla.estado == EstadoCasilla.CUBIERTA:
            casilla.estado = EstadoCasilla.CON_BANDERA
        elif casilla.estado == EstadoCasilla.CON_BANDERA:
            casilla.estado = EstadoCasilla.CUBIERTA

    def verificar_tablero(self) -> EstadoPartida:
        """
        Con esto evaluaremos matemáticamente si el jugador ya despejó todas las casillas seguras.
        """
        # Si ya perdimos (por abrir_casilla), simplemente devolvemos ese estado
        if self.estado_actual == EstadoPartida.PERDIDA:
            return self.estado_actual
            
        # Contamos cuántas casillas seguras existen en total y cuántas hemos abierto
        casillas_seguras_totales = (self.filas * self.columnas) - self.minas_totales
        casillas_seguras_descubiertas = 0
        
        for f in range(self.filas):
            for c in range(self.columnas):
                casilla = self.casillas[f][c]
                if not casilla.tiene_mina and casilla.estado == EstadoCasilla.DESCUBIERTA:
                    casillas_seguras_descubiertas += 1
                    
        # Si ya abrimos todas las que no son minas, ¡ganamos!
        if casillas_seguras_descubiertas == casillas_seguras_totales:
            self.estado_actual = EstadoPartida.GANADA
            
        return self.estado_actual
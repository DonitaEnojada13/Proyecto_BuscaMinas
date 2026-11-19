import time
from src.modelo.tablero_factory import TableroFactory
# Importamos todo directamente del nuevo archivo enums.py para evitar problemas de acomplamiento
from src.modelo.enums import Dificultad, EstadoPartida, EstadoCasilla
class Temporizador:
    """Maneja el tiempo de la partida en segundos."""
    def __init__(self):
        self.inicio: float = 0
        self.corriendo: bool = False
        self.segundos_transcurridos: int = 0

    def iniciar(self) -> None:
        self.inicio = time.time()
        self.corriendo = True

    def detener(self) -> None:
        if self.corriendo:
            self.segundos_transcurridos = int(time.time() - self.inicio)
            self.corriendo = False

    def reiniciar(self) -> None:
        self.inicio = 0
        self.segundos_transcurridos = 0
        self.corriendo = False

    def obtener_tiempo(self) -> int:
        if self.corriendo:
            return int(time.time() - self.inicio)
        return self.segundos_transcurridos


class JuegoControlador:
    """
    El cerebro central (Controlador) en la arquitectura MVC.
    Recibe las interacciones del usuario, actualiza el Modelo y notifica a la Vista.
    """
    def __init__(self, vista):
        self.vista = vista
        self.modelo = None
        self.reloj = Temporizador()
        self.primer_movimiento_realizado: bool = False
        self.nivel_actual: Dificultad = Dificultad.FACIL # Nivel por defecto

    def iniciar_juego(self, nivel: Dificultad) -> None:
        """Inicializa una nueva partida desde cero."""
        self.nivel_actual = nivel
        # Usamos el patrón Factory para crear el tablero
        self.modelo = TableroFactory.crear_tablero(nivel)
        
        self.reloj.reiniciar()
        self.primer_movimiento_realizado = False
        
        # Le decimos a la vista que dibuje la cuadrícula de botones
        self.vista.dibujar_tablero(self.modelo.filas, self.modelo.columnas)

    def reiniciar_juego(self) -> None:
        """Reinicia el juego en la misma dificultad actual."""
        self.iniciar_juego(self.nivel_actual)

    def manejar_clic_izquierdo(self, fila: int, columna: int) -> None:
        """Lógica al descubrir una casilla."""
        if self.modelo.estado_actual != EstadoPartida.EN_CURSO:
            return

        # Si es el primer clic de todo el juego, arrancamos la maquinaria
        if not self.primer_movimiento_realizado:
            self.primer_movimiento_realizado = True
            self.reloj.iniciar()
            # La rúbrica dice que el primer clic SÍ puede ser mina, así que las generamos tal cual
            self.modelo.generar_minas()
            self.modelo.calcular_vecinos()

        # Le decimos al modelo matemático que abra la casilla
        self.modelo.abrir_casilla(fila, columna)
        
        # Actualizamos la pantalla
        self._sincronizar_vista()

    def manejar_clic_derecho(self, fila: int, columna: int) -> None:
        """Lógica al poner/quitar una bandera."""
        if self.modelo.estado_actual != EstadoPartida.EN_CURSO:
            return
            
        self.modelo.poner_bandera(fila, columna)
        self._sincronizar_vista()

    def _sincronizar_vista(self) -> None:
        """
        Actúa como el notificador del patrón Observer. Revisa el estado de todas 
        las casillas en el modelo y le exige a la vista que las actualice visualmente.
        """
        # 1. Actualizamos todos los botones
        for f in range(self.modelo.filas):
            for c in range(self.modelo.columnas):
                casilla = self.modelo.casillas[f][c]
                self.vista.actualizar_casilla(casilla)

        # 2. Revisamos si el juego ya terminó para detener el reloj
        estado = self.modelo.verificar_tablero()
        
        if estado == EstadoPartida.PERDIDA:
            self.reloj.detener()
            self.vista.mostrar_derrota()
            
        elif estado == EstadoPartida.GANADA:
            self.reloj.detener()
            self.vista.mostrar_victoria()
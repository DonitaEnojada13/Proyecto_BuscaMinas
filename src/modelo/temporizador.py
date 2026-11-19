import time


class Temporizador:
    """Maneja el conteo del tiempo de la partida en segundos."""

    def __init__(self) -> None:
        self.inicio: float = 0.0
        self.corriendo: bool = False
        self.segundos_transcurridos: int = 0

    def iniciar(self) -> None:
        """Arranca el conteo tomando la marca de tiempo actual."""
        self.inicio = time.time()
        self.corriendo = True

    def detener(self) -> None:
        """Congela el conteo y guarda los segundos transcurridos."""
        if self.corriendo:
            self.segundos_transcurridos = int(time.time() - self.inicio)
            self.corriendo = False

    def reiniciar(self) -> None:
        """Restablece el temporizador a cero."""
        self.inicio = 0.0
        self.segundos_transcurridos = 0
        self.corriendo = False

    def obtener_tiempo(self) -> int:
        """Devuelve el tiempo transcurrido en segundos enteros."""
        if self.corriendo:
            return int(time.time() - self.inicio)
        return self.segundos_transcurridos
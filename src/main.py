from src.vista.ventana import VentanaBuscaminas
from src.controlador.juego_controlador import JuegoControlador
from src.modelo.enums import Dificultad


def main() -> None:
    """Inicializa los componentes MVC y arranca el Buscaminas."""

    # Creamos la ventana que verá el jugador
    vista = VentanaBuscaminas()

    # Creamos el controlador y le pasamos la vista
    controlador = JuegoControlador(vista)

    # Conectamos la vista con el controlador
    vista.asignar_controlador(controlador)

    # Iniciamos una partida en dificultad fácil
    controlador.iniciar_juego(Dificultad.FACIL)

    # Abrimos la ventana y esperamos las acciones del jugador
    vista.iniciar()


if __name__ == "__main__": 
    main()

from src.vista.ventana import VentanaBuscaminas
from src.controlador.juego_controlador import JuegoControlador


def main() -> None:
    """Inicializa los componentes MVC y arranca el Buscaminas."""

    # Creamos la ventana que verá el jugador
    vista = VentanaBuscaminas()

    # Creamos el controlador y le pasamos la vista
    controlador = JuegoControlador(vista)

    # Conectamos la vista con el controlador
    vista.asignar_controlador(controlador)

    # Abrimos la ventana y esperamos las acciones del jugador
    vista.iniciar()


if __name__ == "__main__":
    main()
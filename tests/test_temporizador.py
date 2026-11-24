from src.modelo.temporizador import Temporizador


def test_empieza_en_cero():
    """Comprueba que el reloj inicia apagado y en cero"""
    reloj = Temporizador()  #Creamos un reloj nuevo para probar

    assert reloj.corriendo is False
    assert reloj.obtener_tiempo() == 0


def test_iniciar(monkeypatch):
    """Comprueba que el reloj comienza a correr."""
    monkeypatch.setattr(
        "src.modelo.temporizador.time.time",
        lambda: 100.0
    )

    reloj = Temporizador()
    reloj.iniciar()

    assert reloj.corriendo is True
    assert reloj.inicio == 100.0
    assert reloj.obtener_tiempo() == 0


def test_cuenta_segundos_mientras_corre(monkeypatch):
    """Comprueba que el reloj cuenta segundos enteros."""
    tiempo_falso = [100.0]

    monkeypatch.setattr(
        "src.modelo.temporizador.time.time",
        lambda: tiempo_falso[0]
    )

    reloj = Temporizador()
    reloj.iniciar()

    tiempo_falso[0] = 105.8

    assert reloj.obtener_tiempo() == 5


def test_detener_congela_el_tiempo(monkeypatch):
    """Comprueba que el tiempo no cambia después de detenerse."""
    tiempo_falso = [100.0]

    monkeypatch.setattr(
        "src.modelo.temporizador.time.time",
        lambda: tiempo_falso[0]
    )

    reloj = Temporizador()
    reloj.iniciar()

    tiempo_falso[0] = 107.4
    reloj.detener()

    assert reloj.corriendo is False
    assert reloj.obtener_tiempo() == 7

    tiempo_falso[0] = 150.0

    assert reloj.obtener_tiempo() == 7


def test_detener_sin_iniciar():
    """Comprueba que detener un reloj apagado no causa problemas."""
    reloj = Temporizador()
    reloj.detener()

    assert reloj.corriendo is False
    assert reloj.obtener_tiempo() == 0


def test_reiniciar_pone_todo_en_cero(monkeypatch):
    """Comprueba que reiniciar limpia el temporizador."""
    tiempo_falso = [100.0]

    monkeypatch.setattr(
        "src.modelo.temporizador.time.time",
        lambda: tiempo_falso[0]
    )

    reloj = Temporizador()
    reloj.iniciar()

    tiempo_falso[0] = 112.0
    reloj.reiniciar()

    assert reloj.corriendo is False
    assert reloj.inicio == 0.0
    assert reloj.obtener_tiempo() == 0


def test_se_puede_empezar_otra_partida(monkeypatch):
    """Comprueba que el reloj funciona después de reiniciarlo."""
    tiempo_falso = [100.0]

    monkeypatch.setattr(
        "src.modelo.temporizador.time.time",
        lambda: tiempo_falso[0]
    )

    reloj = Temporizador()
    reloj.iniciar()

    tiempo_falso[0] = 105.0
    reloj.detener()
    reloj.reiniciar()

    tiempo_falso[0] = 200.0
    reloj.iniciar()

    tiempo_falso[0] = 203.0

    assert reloj.corriendo is True
    assert reloj.obtener_tiempo() == 3

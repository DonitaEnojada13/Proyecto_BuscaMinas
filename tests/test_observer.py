# tests/test_observer.py
import unittest
from src.modelo.observer import TableroObserver, TableroSubject
from src.modelo.tablero import Tablero
from src.modelo.enums import EstadoCasilla


class ObservadorPrueba(TableroObserver):
    def __init__(self) -> None:
        self.llamadas = 0
        self.ultimo_tablero = None

    def doUpdate(self, tablero: TableroSubject) -> None:
        self.llamadas += 1
        self.ultimo_tablero = tablero


class TestObserver(unittest.TestCase):
    def test_tablero_observer_es_abstracto(self) -> None:
        with self.assertRaises(TypeError):
            TableroObserver()  # type: ignore[abstract]

    def test_subject_registra_y_notifica(self) -> None:
        sujeto = TableroSubject()
        obs1 = ObservadorPrueba()
        obs2 = ObservadorPrueba()

        sujeto.addObserver(obs1)
        sujeto.addObserver(obs2)
        sujeto.doNotify()

        self.assertEqual(obs1.llamadas, 1)
        self.assertEqual(obs2.llamadas, 1)
        self.assertIs(obs1.ultimo_tablero, sujeto)

    def test_tablero_notifica_al_poner_bandera(self) -> None:
        tablero = Tablero(filas=3, columnas=3, minas_totales=1)
        obs = ObservadorPrueba()
        tablero.addObserver(obs)

        tablero.poner_bandera(0, 0)

        self.assertEqual(obs.llamadas, 1)
        self.assertIs(obs.ultimo_tablero, tablero)
        self.assertEqual(tablero.casillas[0][0].estado, EstadoCasilla.CON_BANDERA)

    def test_tablero_notifica_al_abrir_casilla(self) -> None:
        tablero = Tablero(filas=3, columnas=3, minas_totales=1)
        # Colocamos la única mina lejos, en (2, 2), para que (0, 0) sea segura
        tablero.casillas[2][2].poner_mina()
        tablero.calcular_vecinos()

        obs = ObservadorPrueba()
        tablero.addObserver(obs)

        tablero.abrir_casilla(0, 0)

        self.assertEqual(obs.llamadas, 1)
        self.assertEqual(tablero.casillas[0][0].estado, EstadoCasilla.DESCUBIERTA)


if __name__ == "__main__":
    unittest.main()
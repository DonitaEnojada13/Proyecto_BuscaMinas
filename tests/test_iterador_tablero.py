from src.modelo.tablero import Tablero
from src.modelo.iterador_tablero import IteradorTablero

import pytest


def test_tablero_invalido():
    """
    TEST
    Test de quiebre para un tablero que no existe
    """
    with pytest.raises(ValueError):
        IteradorTablero(None)

@pytest.fixture
def tablero_p():
    return Tablero(2, 3, 1)

def test_iterador_correcto(tablero_p):
    """
    TEST
    Test para verificar que el iterador se comporta de manera correcta
    """

    esperadas = [(0, 0), (0, 1), (0, 2),
                 (1, 0), (1, 1), (1, 2)]
    
    
    iterador = IteradorTablero(tablero_p)

    obtenidas= []

    while iterador.has_next():
        casilla = next(iterador)
        obtenidas.append((casilla.fila, casilla.columna))

    assert esperadas == obtenidas
    assert not iterador.has_next()
    with pytest.raises(StopIteration):
        next(iterador)


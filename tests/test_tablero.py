from src.modelo.enums import EstadoPartida, EstadoCasilla
from src.modelo.casilla import Casilla
from src.modelo.tablero import Tablero

import pytest

@pytest.mark.parametrize("filas, columnas, minas_totales", [
    (9, 9, 10),
    (16, 16, 40),
    (16, 30, 99),
    (3, 3, 1)
])
def test_creacion_valida_tablero(filas, columnas, minas_totales):
    """
    TEST
    Caso donde se crean los tableros de manera valida 
    """
    tablero_p = Tablero(filas, columnas, minas_totales)

    assert tablero_p.filas == filas
    assert tablero_p.columnas == columnas
    assert tablero_p.minas_totales == minas_totales
    assert tablero_p.estado_actual == EstadoPartida.EN_CURSO
    
    # Verdificamos que el tamano de corresponde a las filas
    assert len(tablero_p.casillas) == filas

    for fila in tablero_p.casillas:
        # cada fila tiene unas sublistas de tamano columna
        assert len(fila) == columnas

        for casilla in fila:
            assert isinstance(casilla, Casilla)
            assert casilla.tiene_mina is False


@pytest.mark.parametrize("filas, columnas, minas_totales", [
    (0, 9, 10),
    (-9, 9, 10),
    (9, 0, 40),
    (9, -9,40),
    (3, 3, 0),
    (3, 3, 27),
    (3, 3, 9),
    (3, 3, -1)
])
def test_creacion_invalida_tablero(filas, columnas, minas_totales):
    """
    TEST
    Ponemos a prueba los casos donde el tablero se rompe 
    """

    with pytest.raises(ValueError) as info_error:
        Tablero(filas, columnas, minas_totales)

@pytest.fixture
def tablero_i():
    return Tablero(2, 3, 1)
def test_iterador_tablero(tablero_i):

    pruebas = [(0, 0), (0, 1), (0, 2),
              (1, 0), (1, 1), (1, 2)]
    obtenidas = []
    for casilla in tablero_i:
        obtenidas.append((casilla.fila, casilla.columna))

    assert pruebas == obtenidas

    obtenidas_2 = []
    for casilla in tablero_i:
        obtenidas_2.append((casilla.fila, casilla.columna))

    assert obtenidas_2 == pruebas

        
@pytest.fixture
def tablero_p():
    return Tablero(9, 9, 10)
def test_generacion_de_minas(tablero_p):
    """
    TEST
    Generacion correcta de minas en todo el tablero
    """
    
    tablero_p.generar_minas()
    minas_prueba = 0

    for fila in tablero_p.casillas:
        for casilla in fila:
            if casilla.tiene_mina:
                minas_prueba += 1
    assert minas_prueba == tablero_p.minas_totales
def test_doble_llamada_generar_minas(tablero_p):
    """
    TEST
    Mandar a llamar dos veces o mas la funcion de generar minas
    """
    tablero_p.generar_minas()
    tablero_p.generar_minas()
    minas_prueba = 0


    for fila in tablero_p.casillas:
        for casilla in fila:
            if casilla.tiene_mina:
                minas_prueba += 1
    assert minas_prueba == tablero_p.minas_totales
    

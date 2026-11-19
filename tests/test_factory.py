from src.modelo.tablero import Tablero
from src.modelo.tablero_factory import TableroFactory
from src.modelo.enums import Dificultad

import pytest



@pytest.mark.parametrize("dificultad, filas, columnas, minas_totales", [
    (Dificultad.FACIL, 9, 9, 10),
    (Dificultad.MEDIO, 16, 16, 40),
    (Dificultad.DIFICIL, 16, 30, 99)
])
def test_creaciones_validas(dificultad, filas, columnas, minas_totales):
    """
    TEST
    Ponemos a prueba la creacion de tres tableros con sus respectivas
    dificultades
    """
    
    tablero_p = TableroFactory.crear_tablero(dificultad)

    assert isinstance(tablero_p, Tablero)

    assert tablero_p.filas == filas
    assert tablero_p.columnas == columnas
    assert tablero_p.minas_totales == minas_totales

@pytest.mark.parametrize("dificultad_invalida", ["Facil", "NULL", None, 123])
def test_creacion_dificultad_invalida(dificultad_invalida):
    """
    TEST
    Ponemos a prueba la creacion de un tablero con una dificultad inexistente
    """

    with pytest.raises(ValueError) as info_error:
        TableroFactory.crear_tablero(dificultad_invalida)

    assert "Nivel de dificultad no soportado" in str(info_error.value)
        
    
    

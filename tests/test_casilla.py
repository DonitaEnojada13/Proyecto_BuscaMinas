from src.modelo.casilla import Casilla
from src.modelo.enums import EstadoCasilla

def test_inicializacion_con_argumentos_casilla():

    casilla_p = Casilla(2,2)

    assert casilla_p.fila == 2
    assert casilla_p.columna == 2

    assert casilla_p.tiene_mina == False
    assert casilla_p.minas_vecinas == 0

    assert casilla_p.estado == EstadoCasilla.CUBIERTA

    """
    TEST (VERDADERO)

    La casilla no estaba descubierta y no tenia bandera
    """
def test_descubrir_casilla():

    casilla_p = Casilla(0,0)

    casilla_p.descubrir()

    assert casilla_p.estado == EstadoCasilla.DESCUBIERTA


    """
    TEST (VERDADERO)

    La casilla tiene una bandera, no pasa nada
    """
def test_descubrir_casilla_con_bandera():

    casilla_p = Casilla(0,0)

    casilla_p.estado = EstadoCasilla.CON_BANDERA
    casilla_p.descubrir()

    assert casilla_p.estado == EstadoCasilla.CON_BANDERA
    

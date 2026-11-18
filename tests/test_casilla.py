from src.modelo.casilla import Casilla
from src.modelo.enums import EstadoCasilla
import pytest


@pytest.fixture
def casilla_p():
    return Casilla(1,1)

def test_inicializacion_con_argumentos_casilla(casilla_p):
    """
    TEST (VERDADERO)    
    Los parametros iniciales de la instancia son los mismos
    """
    assert casilla_p.fila == 1
    assert casilla_p.columna == 1

    assert casilla_p.tiene_mina is False
    assert casilla_p.minas_vecinas == 0

    assert casilla_p.estado == EstadoCasilla.CUBIERTA

def test_coordenadas_invalidas():
    """
    TEST
    La instancia recibe coordenadas invalidas
    """
    with pytest.raises(ValueError) as info_error:
        Casilla(-1,-2)

    assert "coordenada no puede ser negativa" in str(info_error.value)


def test_descubrir_casilla(casilla_p):
    """
    TEST (VERDADERO)
    La casilla no estaba descubierta y no tenia bandera
    """
    casilla_p.descubrir()

    assert casilla_p.estado == EstadoCasilla.DESCUBIERTA


def test_descubrir_casilla_con_bandera(casilla_p):
    """
    TEST (VERDADERO)
    La casilla tiene una bandera, no pasa nada
    """
    
    casilla_p.estado = EstadoCasilla.CON_BANDERA
    casilla_p.descubrir()

    assert casilla_p.estado == EstadoCasilla.CON_BANDERA

def test_cambiar_bandera_estado_cubierta(casilla_p):
    """
    TEST
    Se cambia el estado de la bandera en una casilla cubierta 
    """
    casilla_p.cambiar_bandera()
    
    assert casilla_p.estado == EstadoCasilla.CON_BANDERA

def test_cambiar_bandera_estado_bandera(casilla_p):
    """
    TEST
    Se cambia el estado de la bandera en una casilla con bandera 
    """
    casilla_p.estado = EstadoCasilla.CON_BANDERA

    casilla_p.cambiar_bandera()

    assert casilla_p.estado == EstadoCasilla.CUBIERTA

def test_interaccion_casilla_descubierta_y_bandera(casilla_p):
    """
    TEST
    Se comprueba el estado de la  casilla ya descubierta  
    """
    casilla_p.estado = EstadoCasilla.DESCUBIERTA

    casilla_p.cambiar_bandera()

    assert casilla_p.estado == EstadoCasilla.DESCUBIERTA
    
def test_poner_mina_casilla(casilla_p):
    """
    TEST
    Al poner la mina, la casilla actualiza su
    estado
    """
    casilla_p.poner_mina()

    assert casilla_p.tiene_mina is True

def test_aumentar_cantidad_minas(casilla_p):
    """
    TEST
    Caso donde aumentamos la cantidad de minas circundantes
    """
    casilla_p.actualizar_minas()

    assert casilla_p.minas_vecinas == 1

def test_superar_mas_de_ocho_minas(casilla_p):
    """
    TEST
    Verificamos que no se excedan mas de ocho minas
    """
    # Un ciclo para actualizar 8 veces la mina
    for _ in range(8):
        casilla_p.actualizar_minas()

        
    with pytest.raises(ValueError) as info_error:
        casilla_p.actualizar_minas()
        
    assert "No puede tener mas de ocho minas" in str(info_error.value)




    

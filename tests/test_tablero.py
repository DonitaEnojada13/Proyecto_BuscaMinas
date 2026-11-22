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

@pytest.fixture
def tablero_v():
    return Tablero(3, 3, 2)
def test_probar_vecinos(tablero_v):
    
    tablero_v.casillas[0][0].poner_mina()
    tablero_v.casillas[0][2].poner_mina()
    
    tablero_v.calcular_vecinos()
    
    esperados = {
        (0, 1): 2,
        (1, 0): 1,
        (1, 1): 2,
        (1, 2): 1,
        (2, 0): 0,
        (2, 1): 0,
        (2, 2): 0,
    }
    
    for (f, c), minas_esperadas in esperados.items():
        assert tablero_v.casillas[f][c].minas_vecinas == minas_esperadas
        
    tablero_v.calcular_vecinos()
        
    for (f, c), minas_esperadas in esperados.items():
        assert tablero_v.casillas[f][c].minas_vecinas == minas_esperadas

@pytest.mark.parametrize("estado_final", [
    EstadoPartida.PERDIDA,
    EstadoPartida.GANADA,
])    
def test_abrir_casilla_estados_de_juego(tablero_p, estado_final):
    """
    TEST
    Test que verifica que abrir casilla no funcione en caso de
    victoria o derrota
    """
    tablero_p.estado_actual = estado_final

    tablero_p.abrir_casilla(0, 0)

    assert tablero_p.casillas[0][0].estado == EstadoCasilla.CUBIERTA
    
    
@pytest.mark.parametrize("fila, columna", [
    (-1, 0),
    (0, -1),
    (9, 0),
    (0, 9),
    (9, 9)
])
def test_abrir_casilla_fuera_de_rang(tablero_p, fila, columna):
    """
    TEST
    Test que verifica la imposibilidad de abrir una casilla de
    coordenadas invalidas o excedentes
    """
    with pytest.raises(IndexError):
        tablero_p.abrir_casilla(fila, columna)


def test_abrir_casilla_con_bandera(tablero_p):
    """
    TEST
    Test que verfica el cambio de estado al abrir una bandera
    con una casilla
    """
    tablero_p.casillas[0][0].poner_mina()
    
    tablero_p.casillas[0][0].estado = EstadoCasilla.CON_BANDERA

    tablero_p.abrir_casilla(0, 0)

    assert tablero_p.casillas[0][0].estado == EstadoCasilla.CON_BANDERA
    assert tablero_p.estado_actual == EstadoPartida.EN_CURSO

def test_abrir_casilla_con_mina(tablero_p):
    """
    TEST
    Test que verifica cambio de estado al abrir una casilla con una
    mina 
    """
    
    tablero_p.casillas[0][0].poner_mina()

    tablero_p.abrir_casilla(0,0)

    assert tablero_p.casillas[0][0].estado == EstadoCasilla.DESCUBIERTA

    assert tablero_p.estado_actual == EstadoPartida.PERDIDA

def test_abrir_casilla_con_minas_vecinas(tablero_p):
    """
    TEST
    Verificamos que el tablero siga comportandose de manera normal
    al abrir una casilla con minas vecinas
    """

    tablero_p.casillas[0][0].poner_mina()

    tablero_p.calcular_vecinos()
    
    tablero_p.abrir_casilla(0, 1)

    assert tablero_p.casillas[0][1].estado == EstadoCasilla.DESCUBIERTA

    assert tablero_p.estado_actual == EstadoPartida.EN_CURSO

    descubiertas = 0
    for casilla in tablero_p:
        if casilla.estado == EstadoCasilla.DESCUBIERTA:
            descubiertas += 1

    assert descubiertas == 1

@pytest.fixture
def tablero_m():
    return Tablero(3, 3, 1)
def test_abrir_casilla_cascada(tablero_m):
    """
    TEST
    Test para comprobar que el algoritmo que va abriendo las
    casillas funcione de manera correcta
    """

    tablero_m.casillas[0][0].poner_mina()

    tablero_m.calcular_vecinos()

    tablero_m.abrir_casilla(2, 2)

    assert tablero_m.casillas[0][0].estado == EstadoCasilla.CUBIERTA

    descubiertas = 0
    for casilla in tablero_m:
        if casilla.estado == EstadoCasilla.DESCUBIERTA:
            descubiertas += 1

    assert descubiertas == 8

    assert tablero_m.estado_actual == EstadoPartida.GANADA
    

def test_abrir_casacada_pero_hay_banderas(tablero_m):
    """
    TEST
    Test para verificar el caso donde hay una bandera duranete
    el descubrimiento de las casillas 
    """

    tablero_m.casillas[0][0].poner_mina()
    
    tablero_m.casillas[0][1].estado = EstadoCasilla.CON_BANDERA

    tablero_m.calcular_vecinos()

    tablero_m.abrir_casilla(2, 2)

    assert tablero_m.casillas[0][1].estado == EstadoCasilla.CON_BANDERA

    assert tablero_m.casillas[0][0].estado == EstadoCasilla.CUBIERTA

    descubiertas = 0
    for casilla in tablero_m:
        if casilla.estado == EstadoCasilla.DESCUBIERTA:
            descubiertas += 1

    assert descubiertas == 7

    assert tablero_m.estado_actual == EstadoPartida.EN_CURSO

@pytest.mark.parametrize("fila, columna", [
    (-1, 0),
    (0, -1),
    (9, 0),
    (0, 9),
    (9, 9)
])
def test_poner_bandera_invalida(tablero_p, fila, columna):
    """
    TEST
    Test de quiebre cuando se pasan coordenadas invalidas
    """
    with pytest.raises(IndexError):
        tablero_p.poner_bandera(fila, columna)

@pytest.mark.parametrize("estado_prueba", [
    EstadoPartida.PERDIDA,
    EstadoPartida.GANADA,
])
def test_poner_bandera_durante_estado_final(tablero_p, estado_prueba):
    """
    TEST
    Test para comprobar que no se activo ninguna bandera ni cambio el
    estado del juego
    """
    tablero_p.estado_actual = estado_prueba

    tablero_p.poner_bandera(0, 0)

    assert tablero_p.casillas[0][0].estado == EstadoCasilla.CUBIERTA
    assert tablero_p.estado_actual == estado_prueba

def test_poner_bandera_dos_veces(tablero_p):
    """
    TEST
    Test para comprobar que el metodo de poner_bandera() no cause problemas
    al ser llamado por segunda(o mas) veces
    """

    tablero_p.poner_bandera(0, 0)

    assert tablero_p.casillas[0][0].estado == EstadoCasilla.CON_BANDERA

    tablero_p.poner_bandera(0, 0)

    assert tablero_p.casillas[0][0].estado == EstadoCasilla.CUBIERTA

def test_poner_bandera_casilla_descubierta(tablero_p):
    """
    TEST
    Test para verificar que no haya problemas al poner bandera en una
    casilla descubierta con anterioridad
    """
    
    tablero_p.casillas[0][0].estado = EstadoCasilla.DESCUBIERTA

    tablero_p.poner_bandera(0, 0)

    assert tablero_p.casillas[0][0].estado == EstadoCasilla.DESCUBIERTA

def test_verificar_tablero_derrota(tablero_m):
    """
    TEST
    Test para verificar que se 
    """

    tablero_m.casillas[0][0].poner_mina()

    for casilla in tablero_m:
        if casilla.tiene_mina is False:
            casilla.estado = EstadoCasilla.DESCUBIERTA
            
    tablero_m.estado_actual = EstadoPartida.PERDIDA

    resultado = tablero_m.verificar_tablero()

    assert resultado == EstadoPartida.PERDIDA

    assert tablero_m.estado_actual == EstadoPartida.PERDIDA

def test_verificar_partida_sigue_en_curso(tablero_m):
    """
    TEST
    Test para verificar que la partida sigue en curso
    """

    tablero_m.casillas[0][0].poner_mina()
     
    tablero_m.casillas[0][1].estado = EstadoCasilla.CON_BANDERA
    tablero_m.casillas[2][2].estado = EstadoCasilla.CUBIERTA

    resultado = tablero_m.verificar_tablero()

    assert resultado == EstadoPartida.EN_CURSO

    assert tablero_m.estado_actual == EstadoPartida.EN_CURSO

def test_verificar_partida_con_victoria(tablero_m):

    tablero_m.casillas[0][0].poner_mina()

    for casilla in tablero_m:
        if casilla.tiene_mina is False:
            casilla.estado = EstadoCasilla.DESCUBIERTA

    resultado = tablero_m.verificar_tablero()
            
    assert resultado == EstadoPartida.GANADA
    
    assert tablero_m.estado_actual == EstadoPartida.GANADA

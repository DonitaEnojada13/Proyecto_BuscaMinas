from src.modelo.enums import EstadoCasilla
class Casilla:
    
    """
    Representa una celda individual dentro del tablero del Buscaminas.
    Maneja sus propias coordenadas, su contenido (mina o número) y su estado visual.
    Atributos de instancia.
    """
    
    def __init__(self, fila: int, columna: int):

        # Validacion, creo que si modificaos el controlador, esto se puede
        # quitar despues
        if fila < 0 or columna < 0:
            raise ValueError("La coordenada no puede ser negativa")
        
        # Atributos de posición (útiles para la interfaz y la expansión)
        self.fila: int = fila
        self.columna: int = columna        

        # Atributos de contenido
        self.tiene_mina: bool = False
        self.minas_vecinas: int = 0
        
        # Estado inicial obligatorio
        self.estado: EstadoCasilla = EstadoCasilla.CUBIERTA

    def descubrir(self):
        if self.estado == EstadoCasilla.CUBIERTA:
            self.estado = EstadoCasilla.DESCUBIERTA

    def cambiar_bandera(self):
        if self.estado == EstadoCasilla.CUBIERTA:
            self.estado = EstadoCasilla.CON_BANDERA

        elif self.estado == EstadoCasilla.CON_BANDERA:
            self.estado = EstadoCasilla.CUBIERTA

    def poner_mina(self):
        if self.tiene_mina is False:
            self.tiene_mina = True

    def actualizar_minas(self):
        if self.minas_vecinas >= 8:
             raise ValueError("No puede tener mas de ocho minas")
         
        self.minas_vecinas += 1
            
        
if __name__ == '__main__':
    print("--- Iniciando pruebas rapidas de Casilla ---")
    
    mi_casilla = Casilla(2, 4)
    print(f"Coordenadas fil,col: {mi_casilla.fila}, {mi_casilla.columna}")
    print(f"Estado inicial: {mi_casilla.estado}")
    
    mi_casilla.cambiar_bandera()
    print(f"Estado tras cambio de bandera: {mi_casilla.estado}")
    
    mi_casilla.descubrir()
    print(f"Estado tras descubrir() con bandera: {mi_casilla.estado}")

    mi_casilla.cambiar_bandera()
    print(f"Estado tras cambio de bandera: {mi_casilla.estado}")

    mi_casilla.descubrir()
    print(f"Estado tras descubrir sin bandera: {mi_casilla.estado}")

    print("--- Fin de las pruebas ---")

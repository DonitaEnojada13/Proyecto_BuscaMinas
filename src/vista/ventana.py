import tkinter as tk
from tkinter import messagebox
from typing import List, Dict
from src.modelo.casilla import Casilla
from src.modelo.enums import Dificultad, EstadoCasilla


class VentanaBuscaminas:
    """
    Interfaz gráfica del juego (Vista) construida con Tkinter.
    Se encarga únicamente de renderizar el tablero, el reloj y los controles,
    delegando toda la lógica de eventos al JuegoControlador.
    """

    COLORES_NUMEROS: Dict[int, str] = {
        1: "#0000FF",  # Azul
        2: "#008200",  # Verde
        3: "#FF0000",  # Rojo
        4: "#000084",  # Azul marino
        5: "#840000",  # Rojo oscuro
        6: "#008284",  # Turquesa
        7: "#000000",  # Negro
        8: "#808080",  # Gris
    }

    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Buscaminas MVC")
        self.root.resizable(False, False)

        self.controlador = None
        self.botones: List[List[tk.Button]] = []

        # Contenedores principales
        self.frame_superior = tk.Frame(self.root, padx=10, pady=8)
        self.frame_superior.pack(fill=tk.X)

        self.frame_tablero = tk.Frame(self.root, padx=10, pady=10)
        self.frame_tablero.pack()

        self._crear_panel_superior()
        self.root.bind("<F11>", lambda _e: self.alternar_pantalla_completa()) #teclas para funciones de pantalla completa
        self.root.bind("<Escape>", lambda _e: self._salir_pantalla_completa())
        self.root.bind("<f>", lambda _e: self.alternar_pantalla_completa())
        self.root.bind("<F>", lambda _e: self.alternar_pantalla_completa())
        self._actualizar_reloj()

    def asignar_controlador(self, controlador) -> None:
        """Vincula la vista con el controlador para evitar dependencias circulares."""
        self.controlador = controlador

    def _crear_panel_superior(self) -> None:
        """Construye los botones de dificultad, el botón de reinicio y el cronómetro."""
        frame_dificultad = tk.Frame(self.frame_superior)
        frame_dificultad.pack(side=tk.LEFT)

        tk.Button(
            frame_dificultad,
            text="Fácil",
            command=lambda: self._cambiar_dificultad(Dificultad.FACIL),
        ).pack(side=tk.LEFT, padx=2)

        tk.Button(
            frame_dificultad,
            text="Medio",
            command=lambda: self._cambiar_dificultad(Dificultad.MEDIO),
        ).pack(side=tk.LEFT, padx=2)

        tk.Button(
            frame_dificultad,
            text="Difícil",
            command=lambda: self._cambiar_dificultad(Dificultad.DIFICIL),
        ).pack(side=tk.LEFT, padx=2)

        tk.Button(
            self.frame_superior,
            text="Reiniciar",
            command=self._al_reiniciar,
        ).pack(side=tk.LEFT, padx=12)

        tk.Button(#Botón necesario para salir del juego sin usar Ctrl + C en terminal
            self.frame_superior,
            text="Salir",
            command=self._al_salir,
        ).pack(side=tk.LEFT, padx=2)

        tk.Button( #Botón pantalla completa c:
            self.frame_superior,
            text="Cambiar pantalla",
            command=self.alternar_pantalla_completa,
        ).pack(side=tk.RIGHT, padx=2)

        self.etiqueta_tiempo = tk.Label(
            self.frame_superior,
            text="Tiempo: 0 s",
            font=("Arial", 11, "bold"),
        )
        self.etiqueta_tiempo.pack(side=tk.RIGHT)

    def _cambiar_dificultad(self, nivel: Dificultad) -> None:
        if self.controlador:
            self.controlador.iniciar_juego(nivel)

    def _al_reiniciar(self) -> None:
        if self.controlador:
            self.controlador.reiniciar_juego()

    def _al_clic_izquierdo(self, fila: int, columna: int) -> None:
        if self.controlador:
            self.controlador.manejar_clic_izquierdo(fila, columna)

    def _al_clic_derecho(self, fila: int, columna: int) -> None:
        if self.controlador:
            self.controlador.manejar_clic_derecho(fila, columna)

    def _al_salir(self) -> None: #Para que termine la app
        """Cierra la aplicación gráfica de forma limpia."""
        self.root.destroy()

    def centrar_ventana(self) -> None:  #Centramos la ventana
        """Centra la ventana principal en la pantalla."""
        self.root.update_idletasks()
        ancho = self.root.winfo_width()
        alto = self.root.winfo_height()
        ancho_pantalla = self.root.winfo_screenwidth()
        alto_pantalla = self.root.winfo_screenheight()

        x = (ancho_pantalla // 2) - (ancho // 2)
        y = (alto_pantalla // 2) - (alto // 2)
        self.root.geometry(f"+{x}+{y}")

    def _salir_pantalla_completa(self) -> None: #Funciones de pantalla completa
        if self.root.attributes("-fullscreen"):
            self.root.attributes("-fullscreen", False)
            self.root.resizable(True, True)
            self.root.geometry("")
            self.root.update_idletasks()
            self.root.resizable(False, False)
            self.root.after(50, self.centrar_ventana)

    def alternar_pantalla_completa(self) -> None:
        if self.root.attributes("-fullscreen"):
            self._salir_pantalla_completa()
        else:
            self.root.attributes("-fullscreen", True)

    def _actualizar_reloj(self) -> None:
        """Refresca el cronómetro en pantalla cada medio segundo."""
        if self.controlador:
            segundos = self.controlador.reloj.obtener_tiempo()
            self.etiqueta_tiempo.config(text=f"Tiempo: {segundos} s")
        self.root.after(500, self._actualizar_reloj)

    def dibujar_tablero(self, filas: int, columnas: int) -> None:
        """Limpia el tablero anterior y dibuja una cuadrícula nueva de botones."""
        for widget in self.frame_tablero.winfo_children():
            widget.destroy()

        self.botones = []

        for f in range(filas):
            fila_botones: List[tk.Button] = []
            for c in range(columnas):
                boton = tk.Button(
                    self.frame_tablero,
                    text="",
                    width=2,
                    height=1,
                    font=("Arial", 10, "bold"),
                    bg="#cccccc",
                    relief=tk.RAISED,
                    command=lambda fila=f, col=c: self._al_clic_izquierdo(fila, col),
                )
                # Compatibilidad clic derecho en Linux/Windows (<Button-3>) y macOS (<Button-2>)
                boton.bind(
                    "<Button-3>",
                    lambda _e, fila=f, col=c: self._al_clic_derecho(fila, col),
                )
                boton.bind(
                    "<Button-2>",
                    lambda _e, fila=f, col=c: self._al_clic_derecho(fila, col),
                )
                boton.grid(row=f, column=c)
                fila_botones.append(boton)
            self.botones.append(fila_botones)

            self.centrar_ventana() #centramos la ventana

    def actualizar_casilla(self, casilla: Casilla) -> None:
        """Actualiza el aspecto visual de un botón según el estado actual de su Casilla."""
        boton = self.botones[casilla.fila][casilla.columna]

        if casilla.estado == EstadoCasilla.CUBIERTA:
            boton.config(text="", bg="#cccccc", fg="black", relief=tk.RAISED)

        elif casilla.estado == EstadoCasilla.CON_BANDERA:
            boton.config(text="⚑", bg="#cccccc", fg="#cc0000", relief=tk.RAISED)

        elif casilla.estado == EstadoCasilla.DESCUBIERTA:
            if casilla.tiene_mina:
                boton.config(text="✹", bg="#ff4d4d", fg="black", relief=tk.SUNKEN)
            elif casilla.minas_vecinas > 0:
                color = self.COLORES_NUMEROS.get(casilla.minas_vecinas, "black")
                boton.config(
                    text=str(casilla.minas_vecinas),
                    bg="#ededed",
                    fg=color,
                    relief=tk.SUNKEN,
                )
            else:
                boton.config(text="", bg="#ededed", relief=tk.SUNKEN)

    def revelar_minas(self, casillas: List[List[Casilla]]) -> None:
        """Revela las minas y marca las banderas equivocadas al perder."""

        for fila in casillas:
            for casilla in fila:
                boton = self.botones[casilla.fila][casilla.columna]

                if casilla.tiene_mina:
                    if casilla.estado == EstadoCasilla.DESCUBIERTA:
                        color = "#ff4d4d"  # Mina que provocó la derrota
                    else:
                        color = "#ffd6d6"  # Otras minas

                    boton.config(
                        text="✹",
                        bg=color, #Cambia el color de fondo del botón.
                        fg="black", #Hace que el símbolo se dibuje en negro.
                        relief=tk.SUNKEN #Da al botón un aspecto hundido o presionado.
                    )

                elif casilla.estado == EstadoCasilla.CON_BANDERA:
                    boton.config(
                        text="✕",
                        bg="#ffe7a3",
                        fg="#a60000",
                        relief=tk.SUNKEN
                    )

    def mostrar_derrota(self) -> None:
        """Revela las minas y muestra el aviso de derrota."""

        if self.controlador is not None and self.controlador.modelo is not None:
            self.revelar_minas(self.controlador.modelo.casillas)
            self.root.update_idletasks()

        messagebox.showinfo(
            "Fin del juego",
            "¡Pisaste una mina! Has perdido la partida."
        )

    def mostrar_victoria(self) -> None:
        """Muestra el aviso de victoria con el tiempo final."""
        tiempo = self.controlador.reloj.obtener_tiempo() if self.controlador else 0
        messagebox.showinfo(
            "¡Victoria!",
            f"¡Despejaste todo el tablero en {tiempo} segundos!",
        )

    def iniciar(self) -> None:
        """Arranca el bucle principal de la interfaz gráfica."""
        self.root.mainloop()
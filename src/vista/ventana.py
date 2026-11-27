import tkinter as tk
from tkinter import messagebox
from typing import List, Dict
from src.modelo.casilla import Casilla
from src.modelo.enums import Dificultad, EstadoCasilla


class VentanaBuscaminas:
    """
    Interfaz gráfica del juego (Vista) construida con Tkinter.
    Integra menú principal, selector de dificultad y tablero adaptable,
    delegando toda la lógica de negocio al JuegoControlador.
    """

    # Paleta de colores (tema azul oscuro tipo arcade)
    BG_FONDO: str = "#0f172a"          # Azul marino profundo
    BG_PANEL: str = "#1e293b"          # Azul pizarra para encabezados y bordes
    BG_RELOJ: str = "#020617"          # Fondo oscuro tipo marcador digital
    FG_TITULO: str = "#f8fafc"         # Blanco hielo
    FG_ACENTO: str = "#38bdf8"         # Azul cielo brillante

    BG_CUBIERTA: str = "#2563eb"       # Azul vibrante para casillas sin abrir
    BG_CUBIERTA_ACT: str = "#3b82f6"   # Azul claro al pasar/presionar
    BG_BANDERA: str = "#1e3a8a"        # Azul profundo para resaltar la bandera
    FG_BANDERA: str = "#facc15"        # Amarillo dorado brillante
    BG_DESCUBIERTA: str = "#e2e8f0"    # Gris azulado muy claro para lectura limpia
    BG_MINA: str = "#ef4444"           # Rojo vivo para minas detonadas

    COLORES_NUMEROS: Dict[int, str] = {
        1: "#1d4ed8",  # Azul intenso
        2: "#15803d",  # Verde esmeralda
        3: "#dc2626",  # Rojo
        4: "#4338ca",  # Índigo
        5: "#991b1b",  # Rojo oscuro
        6: "#0f766e",  # Turquesa oscuro
        7: "#1e293b",  # Pizarra oscuro
        8: "#475569",  # Gris acero
    }

    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Buscaminas MVC")
        self.root.configure(bg=self.BG_FONDO)
        self.root.resizable(True, True)
        self.root.minsize(480, 480)

        self.controlador = None
        self.botones: List[List[tk.Button]] = []
        self.frame_tablero = None

        # Construcción de las tres pantallas
        self._crear_menu_principal()
        self._crear_menu_dificultad()
        self._crear_pantalla_juego()

        # Arrancamos en el menú principal
        self._mostrar_menu_principal()

        self.root.bind("<Escape>", lambda _e: self._salir_pantalla_completa()) #teclas para funciones de pantalla completa
        self.root.bind("<f>", lambda _e: self.alternar_pantalla_completa())
        self.root.bind("<F>", lambda _e: self.alternar_pantalla_completa())
        self._actualizar_reloj()

    def asignar_controlador(self, controlador) -> None:
        """Vincula la vista con el controlador para evitar dependencias circulares."""
        self.controlador = controlador

    # ------------------------------------------------------------------
    # Construcción de pantallas
    # ------------------------------------------------------------------
    def _crear_menu_principal(self) -> None:
        """Construye la pantalla de inicio con opciones para jugar o salir."""
        self.frame_menu = tk.Frame(self.root, bg=self.BG_FONDO)

        for i in range(3):
            self.frame_menu.grid_rowconfigure(i, weight=1, uniform="fila")
            self.frame_menu.grid_columnconfigure(i, weight=1, uniform="col")

        frame_titulo = tk.Frame(self.frame_menu, bg=self.BG_FONDO)
        frame_titulo.grid(column=0, row=0, columnspan=3)

        tk.Label(
            frame_titulo,
            text="BUSCAMINAS",
            font=("Helvetica", 34, "bold"),
            bg=self.BG_FONDO,
            fg=self.FG_ACENTO,
        ).pack()

        tk.Label(
            frame_titulo,
            text="Edición MVC",
            font=("Helvetica", 14, "bold"),
            bg=self.BG_FONDO,
            fg=self.FG_TITULO,
        ).pack(pady=(4, 0))

        frame_botones = tk.Frame(self.frame_menu, bg=self.BG_FONDO)
        frame_botones.grid(column=1, row=1)

        tk.Button(
            frame_botones,
            text="Empezar juego",
            width=20,
            height=2,
            font=("Helvetica", 14, "bold"),
            bg="#2563eb",
            fg="#ffffff",
            activebackground="#1d4ed8",
            activeforeground="#ffffff",
            bd=0,
            highlightthickness=0,
            cursor="hand2",
            command=self._mostrar_menu_dificultad,
        ).pack(pady=14)

        tk.Button(
            frame_botones,
            text="Salir",
            width=20,
            height=2,
            font=("Helvetica", 14, "bold"),
            bg="#334155",
            fg="#ffffff",
            activebackground="#475569",
            activeforeground="#ffffff",
            bd=0,
            highlightthickness=0,
            cursor="hand2",
            command=self.root.destroy,
        ).pack(pady=14)

    def _crear_menu_dificultad(self) -> None:
        """Construye la pantalla de selección de dificultad."""
        self.frame_dificultad = tk.Frame(self.root, bg=self.BG_FONDO)

        for i in range(3):
            self.frame_dificultad.grid_rowconfigure(i, weight=1, uniform="fila")
            self.frame_dificultad.grid_columnconfigure(i, weight=1, uniform="col")

        tk.Label(
            self.frame_dificultad,
            text="Selecciona la dificultad",
            font=("Helvetica", 26, "bold"),
            bg=self.BG_FONDO,
            fg=self.FG_TITULO,
        ).grid(column=0, row=0, columnspan=3)

        frame_opciones = tk.Frame(self.frame_dificultad, bg=self.BG_FONDO)
        frame_opciones.grid(column=1, row=1, rowspan=2)

        niveles = [
            ("Fácil  (9x9 · 10 minas)", Dificultad.FACIL, "#059669", "#047857"),
            ("Medio  (16x16 · 40 minas)", Dificultad.MEDIO, "#2563eb", "#1d4ed8"),
            ("Difícil  (16x30 · 99 minas)", Dificultad.DIFICIL, "#e11d48", "#be123c"),
        ]

        for texto, nivel, color, color_act in niveles:
            tk.Button(
                frame_opciones,
                text=texto,
                width=24,
                height=2,
                font=("Helvetica", 13, "bold"),
                bg=color,
                fg="#ffffff",
                activebackground=color_act,
                activeforeground="#ffffff",
                bd=0,
                highlightthickness=0,
                cursor="hand2",
                command=lambda n=nivel: self._seleccionar_dificultad(n),
            ).pack(pady=10)

        tk.Button(
            frame_opciones,
            text="Volver al menú",
            width=24,
            height=2,
            font=("Helvetica", 13, "bold"),
            bg="#334155",
            fg="#ffffff",
            activebackground="#475569",
            activeforeground="#ffffff",
            bd=0,
            highlightthickness=0,
            cursor="hand2",
            command=self._mostrar_menu_principal,
        ).pack(pady=(18, 10))

    def _crear_pantalla_juego(self) -> None:
        """Construye el contenedor de la partida (barra superior + tablero)."""
        self.frame_juego = tk.Frame(self.root, bg=self.BG_FONDO)

        self.frame_superior = tk.Frame(
            self.frame_juego,
            bg=self.BG_PANEL,
            padx=14,
            pady=10,
        )
        self.frame_superior.pack(fill=tk.X)

        tk.Button(
            self.frame_superior,
            text="← Regresar",
            font=("Helvetica", 11, "bold"),
            bg="#0284c7",
            fg="#ffffff",
            activebackground="#0369a1",
            activeforeground="#ffffff",
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
            command=self._regresar_a_dificultad,
        ).pack(side=tk.LEFT, padx=(0, 8))

        tk.Button(
            self.frame_superior,
            text="Menú",
            font=("Helvetica", 11, "bold"),
            bg="#334155",
            fg="#ffffff",
            activebackground="#475569",
            activeforeground="#ffffff",
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
            command=self._volver_al_menu,
        ).pack(side=tk.LEFT, padx=(0, 8))

        tk.Button(
            self.frame_superior,
            text="Reiniciar",
            font=("Helvetica", 11, "bold"),
            bg="#2563eb",
            fg="#ffffff",
            activebackground="#1d4ed8",
            activeforeground="#ffffff",
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
            command=self._al_reiniciar,
        ).pack(side=tk.LEFT, padx=(0, 8))

        tk.Button(
            self.frame_superior,
            text="Salir",
            font=("Helvetica", 11, "bold"),
            bg="#991b1b",
            fg="#ffffff",
            activebackground="#7f1d1d",
            activeforeground="#ffffff",
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
            command=self.root.destroy,
        ).pack(side=tk.LEFT, padx=(0, 8))

        tk.Button( #Botón pantalla completa c:
            self.frame_superior,
            text="Cambiar pantalla",
            command=self.alternar_pantalla_completa,
        ).pack(side=tk.RIGHT, padx=2)

        self.etiqueta_tiempo = tk.Label(
            self.frame_juego,
            text="Tiempo: 0 s",
            font=("Courier", 13, "bold"),
            bg=self.BG_RELOJ,
            fg=self.FG_ACENTO,
            padx=12,
            pady=6,
        )
        self.etiqueta_tiempo.pack(anchor=tk.E, padx=14, pady=(6, 0))

        self.contenedor_tablero = tk.Frame(
            self.frame_juego,
            bg=self.BG_FONDO,
            padx=16,
            pady=16,
        )
        self.contenedor_tablero.pack(fill=tk.BOTH, expand=True)

    # ------------------------------------------------------------------
    # Navegación entre pantallas
    # ------------------------------------------------------------------
    def _ocultar_pantallas(self) -> None:
        self.frame_menu.pack_forget()
        self.frame_dificultad.pack_forget()
        self.frame_juego.pack_forget()

    def _mostrar_menu_principal(self) -> None:
        self._ocultar_pantallas()
        self._centrar_ventana(620, 560)
        self.frame_menu.pack(fill="both", expand=True)

    def _mostrar_menu_dificultad(self) -> None:
        self._ocultar_pantallas()
        self._centrar_ventana(620, 580)
        self.frame_dificultad.pack(fill="both", expand=True)

    def _mostrar_pantalla_juego(self, filas: int, columnas: int) -> None:
        self._ocultar_pantallas()

        # Tamaño cómodo de casilla según la densidad del tablero
        if columnas <= 10:
            tam_celda = 58
        elif columnas <= 18:
            tam_celda = 44
        else:
            tam_celda = 38

        ancho_deseado = max(560, columnas * tam_celda + 64)
        alto_deseado = max(560, filas * tam_celda + 120)

        self._centrar_ventana(ancho_deseado, alto_deseado)
        self.frame_juego.pack(fill="both", expand=True)

    # ------------------------------------------------------------------
    # Eventos delegados al controlador
    # ------------------------------------------------------------------

    def _seleccionar_dificultad(self, nivel: Dificultad) -> None:
        if self.controlador:
            self.controlador.iniciar_juego(nivel)

    def _regresar_a_dificultad(self) -> None:
        """Abandona la partida actual y regresa directo al selector de dificultad."""
        if self.controlador:
            self.controlador.reloj.reiniciar()
        self._mostrar_menu_dificultad()

    def _volver_al_menu(self) -> None:
        """Abandona la partida actual y regresa al menú principal."""
        if self.controlador:
            self.controlador.reloj.reiniciar()
        self._mostrar_menu_principal()

    def _al_reiniciar(self) -> None:
        if self.controlador:
            self.controlador.reiniciar_juego()

    def _al_clic_izquierdo(self, fila: int, columna: int) -> None:
        if self.controlador:
            self.controlador.manejar_clic_izquierdo(fila, columna)

    def _al_clic_derecho(self, fila: int, columna: int) -> None:
        if self.controlador:
            self.controlador.manejar_clic_derecho(fila, columna)

    def _centrar_ventana(self, ancho: int, alto: int) -> None:
        """Ajusta la geometría sin salirse de la pantalla y centra la ventana."""
        ancho_pantalla = self.root.winfo_screenwidth()
        alto_pantalla = self.root.winfo_screenheight()

        ancho_final = min(ancho, int(ancho_pantalla * 0.92))
        alto_final = min(alto, int(alto_pantalla * 0.86))

        pos_x = max(0, (ancho_pantalla - ancho_final) // 2)
        pos_y = max(0, (alto_pantalla - alto_final) // 2)

        self.root.geometry(f"{ancho_final}x{alto_final}+{pos_x}+{pos_y}")

    def _salir_pantalla_completa(self) -> None: #Funciones de pantalla completa
        if self.root.attributes("-fullscreen"):
            self.root.attributes("-fullscreen", False)
            self.root.resizable(True, True)
            self.root.geometry("")
            self.root.update_idletasks()
            self.root.resizable(False, False)
            ancho = self.root.winfo_width()
            alto = self.root.winfo_height()
            self.root.after(50, lambda a=ancho, b=alto: self._centrar_ventana(a, b))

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
        """Reconstruye la cuadrícula del tablero con botones grandes y responsivos."""
        if self.frame_tablero is not None:
            self.frame_tablero.destroy()

        self.frame_tablero = tk.Frame(
            self.contenedor_tablero,
            bg=self.BG_PANEL,
            padx=6,
            pady=6,
        )
        self.frame_tablero.pack(fill=tk.BOTH, expand=True)

        # Tamaño de fuente proporcional al número de columnas
        if columnas <= 10:
            tam_fuente = 16
        elif columnas <= 18:
            tam_fuente = 13
        else:
            tam_fuente = 11

        for f in range(filas):
            self.frame_tablero.grid_rowconfigure(f, weight=1, uniform="fila_tab")
        for c in range(columnas):
            self.frame_tablero.grid_columnconfigure(c, weight=1, uniform="col_tab")

        self.botones = []

        for f in range(filas):
            fila_botones: List[tk.Button] = []
            for c in range(columnas):
                boton = tk.Button(
                    self.frame_tablero,
                    text="",
                    font=("Helvetica", tam_fuente, "bold"),
                    bg=self.BG_CUBIERTA,
                    fg=self.FG_TITULO,
                    activebackground=self.BG_CUBIERTA_ACT,
                    activeforeground=self.FG_TITULO,
                    relief=tk.RAISED,
                    bd=2,
                    highlightthickness=0,
                    cursor="hand2",
                    command=lambda fila=f, col=c: self._al_clic_izquierdo(fila, col),
                )
                boton.bind(
                    "<Button-3>",
                    lambda _e, fila=f, col=c: self._al_clic_derecho(fila, col),
                )
                boton.bind(
                    "<Button-2>",
                    lambda _e, fila=f, col=c: self._al_clic_derecho(fila, col),
                )
                boton.grid(row=f, column=c, sticky="nsew", padx=1, pady=1)
                fila_botones.append(boton)
            self.botones.append(fila_botones)

        self._mostrar_pantalla_juego(filas, columnas)

    def actualizar_casilla(self, casilla: Casilla) -> None:
        """Actualiza el aspecto visual de un botón según el estado actual de su Casilla."""
        boton = self.botones[casilla.fila][casilla.columna]

        if casilla.estado == EstadoCasilla.CUBIERTA:
            boton.config(
                text="",
                bg=self.BG_CUBIERTA,
                fg=self.FG_TITULO,
                activebackground=self.BG_CUBIERTA_ACT,
                relief=tk.RAISED,
            )

        elif casilla.estado == EstadoCasilla.CON_BANDERA:
            boton.config(
                text="⚑",
                bg=self.BG_BANDERA,
                fg=self.FG_BANDERA,
                activebackground=self.BG_BANDERA,
                relief=tk.RAISED,
            )

        elif casilla.estado == EstadoCasilla.DESCUBIERTA:
            if casilla.tiene_mina:
                boton.config(
                    text="✹",
                    bg=self.BG_MINA,
                    fg="#ffffff",
                    activebackground=self.BG_MINA,
                    relief=tk.SUNKEN,
                )
            elif casilla.minas_vecinas > 0:
                color = self.COLORES_NUMEROS.get(casilla.minas_vecinas, "#1e293b")
                boton.config(
                    text=str(casilla.minas_vecinas),
                    bg=self.BG_DESCUBIERTA,
                    fg=color,
                    activebackground=self.BG_DESCUBIERTA,
                    relief=tk.SUNKEN,
                )
            else:
                boton.config(
                    text="",
                    bg=self.BG_DESCUBIERTA,
                    activebackground=self.BG_DESCUBIERTA,
                    relief=tk.SUNKEN,
                )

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
                        text="✖",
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
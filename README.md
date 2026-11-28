-------------------------------------
-Repositorio Modelado y Programación 2027-1
-------------------------------------
**-Proyecto 02: Buscaminas MVC**
-------------------------------------
Equipo Omega Dinamita 3.0
-------------------------------------
Integrantes
-------------------------------------

-Bárcenas Lejarazo Karen\
-Cantero Zavaleta Héctor\
-Miranda Vieyra Francisco Cuahutémoc\
-Zúñiga Vilchis Carlos Uriel

--------------------------------------

## Requisitos de instalación y ejecución

Para ejecutar y probar correctamente **Buscaminas** se debe contar con las siguientes herramientas y dependencias:

### 1. Python

Se requiere **Python 3.10 o superior**.

El proyecto está desarrollado en Python aplicando programación orientada a objetos, módulos de la biblioteca estándar ("abc", "random", "collections.abc") y una arquitectura **Modelo–Vista–Controlador (MVC)** con separación entre el motor del juego y la interfaz gráfica, junto con los patrones **Factory** y **Observer**.

### 2. Tkinter

Se requiere **Tkinter** como biblioteca de interfaz gráfica para renderizar el tablero, mostrar el temporizador y responder a los eventos del ratón (clic izquierdo para descubrir casillas y clic derecho para colocar o quitar banderas):

- **En Windows:** Viene instalada por defecto con Python.
- **En Linux (Ubuntu/Debian):** Si no viene instalada, se obtiene con "sudo apt-get install python3-tk".
- **En Linux (Arch Linux):** Se instala con "sudo pacman -S tk".
- **En macOS:** Viene incluida con las distribuciones oficiales de Python.

### 3. pytest

El proyecto utiliza **pytest** para ejecutar las pruebas unitarias del proyecto ubicadas en "tests/".

Puede instalarse con pip o mediante el gestor de paquetes del sistema (por ejemplo, en Arch Linux con
"sudo pacman -S python-pytest").

### 4. Git

Se requiere **Git** para clonar el repositorio del proyecto, trabajar en equipo y mantener el control de versiones.

---

## Resumen de requisitos

| Herramienta           | Requisito / Versión                              |
| --------------------- | ------------------------------------------------ |
| **Python**            | 3.10 o superior                |
| **Interfaz gráfica**  | Tkinter (biblioteca estándar de Python)          |
| **Pruebas unitarias** | pytest                                           |
| **Git**               | Necesario para clonar y gestionar el repositorio |

### Niveles de dificultad

El programa incluye los tres niveles clásicos del Buscaminas, instanciados mediante `TableroFactory`:

| Nivel       | Filas × Columnas | Minas |
| ----------- | ---------------- | ----- |
| **Fácil**   | 9 × 9            | 10    |
| **Medio**   | 16 × 16          | 40    |
| **Difícil** | 16 × 30          | 99    |

---

## Instalación y pruebas

Clona el repositorio y sitúate en la carpeta raíz del proyecto (Modelado_P2/):

git clone https://github.com/CarlosZuV/Modelado_P2
cd Modelado_P2/

Una vez dentro de la carpeta raíz (Modelado_P2):
  -Para la ejecución de las pruebas ejecutamos el comando "pytest" en la terminal y se ejecutarán las pruebas.

  -Para la ejecución del programa:
  Para iniciar el Buscaminas, se debe abrir una terminal desde la carpeta raíz del proyecto y ejecutar uno de los siguientes comandos:
  **Opción 1.** Si el sistema reconoce el comando `python`: `python -m src.main`
  **Opción 2.** Si se utiliza Linux y el comando `python` no está disponible:`python3 -m src.main`
  Ambos comandos permiten ejecutar el proyecto sin necesidad de compilarlo.
  Existen dos comandos porque en algunos sistemas operativos, especialmente en distribuciones de Linux, Python 3 se ejecuta mediante el comando `python3`, mientras que `python` puede no estar configurado. Esto no representa una diferencia en el funcionamiento del juego, siempre que se utilice una versión de Python compatible con el proyecto (3.10 o superior).
  **Opción 3. Entorno virtual (opcional):** Para mantener separadas las dependencias del proyecto, se puede crear un entorno virtual de Python. Por ejemplo, en Linux: python3 -m venv .venv
  En este ejemplo, .venv es el nombre elegido para la carpeta del entorno virtual, (se puede utilizar otro nombre).
  Para activarlo: source .venv/bin/activate
  Y una vez activado, se puede ejecutar el programa mediante: python -m src.main
  El uso de un entorno virtual es opcional y no es necesario para ejecutar el Buscaminas si Python y las dependencias requeridas ya están instalados.
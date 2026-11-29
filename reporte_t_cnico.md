# Reporte Técnico - Proyecto 2: Buscaminas

## 1. Definición del problema
El proyecto consiste en desarrollar el clásico juego de Buscaminas asegurando una separación estricta entre el motor lógico del juego (Modelo) y la interfaz gráfica (Vista). El programa debe procesar las acciones del usuario (clics para descubrir casillas o colocar banderas) y responder aplicando las reglas tradicionales, incluyendo la expansión automática de casillas vacías y la validación de condiciones de victoria o derrota.

## 2. Arsenal
Elegimos **Python** como nuestro lenguaje principal por su agilidad y su excelente manejo nativo de la Programación Orientada a Objetos. Aunque el equipo tiene experiencia previa con Java y C++, queríamos evitar la sobrecarga de configurar motores gráficos pesados como JavaFX. Python nos incluye `Tkinter` desde su instalación base, lo cual nos permitió levantar una interfaz gráfica limpia e intuitiva en muy poco tiempo, dejándonos espacio para enfocarnos en lo que realmente evalúa el proyecto: una buena arquitectura y la correcta aplicación de patrones de diseño.

## 3. Análisis del problema
Uno de los principales retos fue gestionar correctamente los diferentes estados de las casillas y la expansión automática al descubrir una casilla vacía. Para resolverlo, utilizamos un recorrido iterativo mediante una pila. También consideramos situaciones especiales, como los bordes de la matriz, para evitar acceder a posiciones inexistentes, y la distribución aleatoria de minas, para impedir que dos se coloquen en una misma casilla. Además, buscamos mantener la lógica del tablero independiente de la interfaz gráfica, respetando la arquitectura MVC.
### 3.1. Requisitos funcionales
Los requisitos funcionales describen lo que el programa debe hacer.
**Niveles de dificultad:** ofrecer los tres niveles establecidos: fácil (9 × 9, 10 minas), medio (16 × 16, 40 minas) y difícil (16 × 30, 99 minas).
**Descubrir casillas:** permitir abrir casillas con clic izquierdo y mostrar la cantidad de minas vecinas cuando corresponda.
**Expansión automática:** cuando se descubre una casilla vacía, descubrir automáticamente sus vecinos, sin abrir casillas con bandera.
**Banderas:** permitir colocarlas y retirarlas mediante clic derecho.
**Victoria y derrota:** detectar cuando se descubrieron todas las casillas seguras o cuando el jugador abrió una mina. Al perder, mostrar la ubicación de todas las minas.
**Temporizador:** mostrar el tiempo transcurrido en segundos, iniciándolo con la primera jugada y deteniéndolo cuando termine la partida.
**Reinicio:** permitir comenzar una nueva partida y evitar que se sigan realizando movimientos después de ganar o perder.
### 3.2. Requisitos no funcionales
Estos requisitos describen cómo debe estar organizado el programa y las características de calidad que debe tener.
**Arquitectura MVC:** separar el modelo, la vista y el controlador, evitando que la lógica del juego dependa directamente de Tkinter.
**Organización del código:** utilizar clases y módulos con responsabilidades específicas para facilitar la lectura y el mantenimiento.
**Patrones de diseño:** aplicar al menos dos patrones y justificar su utilidad dentro de la arquitectura.
**Interfaz gráfica:** presentar el tablero y sus controles de manera comprensible y responder a eventos del ratón.
**Pruebas unitarias:** verificar las operaciones principales del motor sin depender de la ejecución de la interfaz gráfica.
### 3.3. Supuestos y casos límite
Para implementar correctamente las reglas, consideramos las siguientes situaciones:
**Un solo jugador:** cada partida es individual y se desarrolla sobre un tablero rectangular.
**Bordes y esquinas:** una casilla interior puede tener ocho vecinos, una del borde cinco y una esquina tres. Es necesario validar las coordenadas para evitar acceder a posiciones inexistentes.
**Distribución de minas:** cada casilla puede contener como máximo una mina.
**Primer movimiento:** la primera casilla descubierta puede contener una mina, ya que el enunciado no exige que sea segura.
**Casillas con bandera:** no deben descubrirse hasta que se retire la bandera.
**Casillas descubiertas:** no deben volver a procesarse como nuevas aperturas.
**Expansión automática:** se implementa mediante una pila que permite recorrer las casillas pendientes de forma iterativa, sin utilizar recursión.
**Fin de la partida:** al ganar o perder, el tablero debe dejar de aceptar movimientos hasta iniciar una nueva partida.

## 4. Patrones de Diseño
Para resolver las limitantes arquitectónicas y cumplir con la separación MVC, aplicamos los siguientes patrones:
* **Factory (Fábrica):** Lo utilizamos para encapsular la creación de los tableros. En lugar de llenar nuestra clase principal de condiciones para determinar el tamaño de la matriz, creamos `TableroFactory`, ubicada en `src/modelo/tablero_factory.py`. Esta clase recibe la dificultad seleccionada y devuelve un objeto `Tablero` con las dimensiones y cantidad de minas correspondientes. Por ejemplo, en dificultad media crea un tablero de 16x16 con 40 minas por distribuir. La colocación aleatoria se realiza después, cuando el controlador procesa el primer clic izquierdo. Elegimos este patrón porque centraliza la configuración de los tableros y evita repetir condiciones en otras clases, facilitando agregar nuevas dificultades sin modificar la lógica principal del juego.
* **Observer (Observador):** Este patrón fue clave para lograr el Modelo-Vista-Controlador. El motor del juego (Modelo) se encarga de calcular la expansión en cascada cuando el usuario toca una casilla vacía, pero como el Modelo tiene prohibido tocar directamente la interfaz, implementamos el patrón Observer. Así, el Controlador se "suscribe" a los cambios del tablero mediante `addObserver()`. Cuando el motor actualiza los estados de varias casillas a la vez, simplemente emite una notificación general con `doNotify()`, y el Controlador, al escucharla mediante `doUpdate()`, actualiza los botones correspondientes en la Vista a través de `_sincronizar_vista()`. Elegimos este patrón en lugar de actualizar directamente la interfaz desde el Modelo, porque permite mantener separadas las responsabilidades y facilita modificar la Vista sin cambiar la lógica del juego.

## 5. Diagrama de Clases (Arquitectura MVC)
A continuación se presenta el diseño estructurado de nuestra solución, donde se aprecia la clara división entre la lógica de datos, la gestión de la ventana visual y los patrones implementados:

![Diagrama de clases mostrando separación MVC, Observer y Factory.](diagrama.png)

## 6. Diccionario de Clases y Métodos
Para evitar ambigüedades durante la codificación, a continuación se detalla la responsabilidad de las clases principales y el propósito de sus métodos más importantes:

### Modelo (La lógica interna)
* **Enums (EstadoCasilla, Dificultad, EstadoPartida):** Sustituyen el uso de textos y booleanos sueltos para evitar estados inválidos. Garantizan que una casilla solo pueda estar Cubierta, Descubierta o Con Bandera; y que la partida solo pueda estar En Curso, Ganada o Perdida.
* **Casilla:** Objeto contenedor. Guarda sus propias coordenadas (fila, columna) para facilitar su actualización en la interfaz gráfica, además de llevar el conteo de sus minas vecinas.
* **Tablero:** El motor matemático.
    * `generar_minas()`: Distribuye aleatoriamente las minas sin repetir posiciones. El controlador lo llama al procesar el primer clic izquierdo.
    * `calcular_vecinos()`: Recorre el tablero una vez colocadas las minas para asignarle a cada casilla segura el número de minas que tiene alrededor.
    * `abrir_casilla(fila, columna)`: Descubre una casilla y, si está vacía, realiza una expansión en cascada mediante una pila iterativa.
    * `verificar_tablero()`: Comprueba si todas las casillas seguras fueron descubiertas para determinar la victoria y devuelve el estado actual de la partida.
* **TableroFactory:** Recibe un nivel de dificultad y construye un objeto `Tablero` con las filas, columnas y minas exactas dictadas por las reglas, aislándonos de la complejidad de su creación.

### Controlador (El puente)
* **JuegoControlador:** Intermediario entre lo que el usuario ve y lo que el motor procesa.
    * `manejar_clic_izquierdo()`: Revisa si es el primer movimiento del juego para iniciar el `Temporizador`. Luego, le pasa la coordenada al modelo y actualiza la vista. Si la partida cambia a Perdida o Ganada, bloquea futuros clics.
    * `reiniciar_juego()`: Método de reseteo. Llama a `iniciar_juego()` con la dificultad actual, lo que crea un tablero nuevo mediante la fábrica, reinicia el reloj y vuelve a dibujar la cuadrícula.

### Vista (La interfaz gráfica)
* **VentanaBuscaminas:** Clase dedicada 100% a `Tkinter`. Sus métodos `dibujar_tablero()` y `actualizar_casilla()` solo se encargan de pintar botones, cambiar colores y mostrar símbolos de banderas y números. No realiza ningún cálculo lógico.
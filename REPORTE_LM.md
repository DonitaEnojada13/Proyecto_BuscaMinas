# Reporte de Uso de Modelos de Lenguaje (REPORTE_LM)
**Equipo:** Omega Dinamita 3.0

## Modelo usado: Gemini.

## Razón de uso general: 
Utilizamos a Gemini como un "traductor arquitectónico". En lugar de pedirle que escribiera el código funcional del juego, le presentamos nuestra lógica base (pensada desde nuestra experiencia en Java) para que nos ayudara a mapearla hacia las mejores prácticas y sintaxis de Python, asímismo este modelo fue usado también para poder
aprender y comprender las prácticas y reglas necesarias para poder hacer uso de dicho lenguaje.

---

### Caso 1: Elección de Lenguaje y Paradigma

* **Prompt utilizado:** "Este proyecto forzosamente debe usar el paradigma de programacion POO, investigue y creo que me guiare por usar la libreria tinker para la interfaz, crees que sea una opcion optima y facil con mis conocimientos de java?." .
* **¿Por qué decidimos usar esta herramienta?:** Necesitábamos rebotar ideas sobre qué tecnología nos convenía más para cumplir con la rúbrica (que exige MVC y patrones Orientados a Objetos), buscando un balance entre aprendizaje de un nuevo lenguaje y eficiencia en el desarrollo.
* **Qué parte de la respuesta aceptamos tal cual:** La sugerencia de usar la idea principal que teniamos en Python utilizando `Tkinter` para la vista gráfica, lo cual nos ahorró la complejidad de dependencias externas. 
* **Qué parte corregimos o descartamos y por qué:** Descartamos la idea inicial que teníamos de separar el proyecto en dos lenguajes distintos (lógica en Python y vista en Rust), ya que el modelo nos hizo notar que mantener la sincronía del MVC y los patrones de diseño sería innecesariamente complejo en un entorno multilenguaje.

### Caso 2: Definición de Estados y Lógica del Tablero

* **Prompt utilizado:** "Yo había pensado en hacer la colocación de minas aleatoria usando algo como punto random... Y para los clics hacer una lista de arreglos para identificar cuál ya se usó y no pueda volver a dar clic ahí."
* **¿Por qué decidimos usar esta herramienta?:** Para pulir nuestra lógica matemática de matrices antes de empezar a programar, validando si el uso de listas en Python nos daría la misma eficiencia de acceso directo que los arreglos en Java.
* **Qué parte de la respuesta aceptamos tal cual:** La implementación de una clase tipo `Enum` para los tres estados exactos de una casilla (Cubierta, Descubierta, Con Bandera), eliminando el uso de booleanos sueltos que generaban ambigüedad. También en equipi desarollamos la estructura base para el patrón `TableroFactory` para manejar las dificultades.

### Caso 3: Conexión de JuegoControlador como Observador
* **Prompt utilizado:** Actualización de JuegoControlador para que implemente TableroObserver y reaccione mediante doUpdate en lugar de llamar manualmente a _sincronizar_vista() tras cada clic.

* **¿Por qué decidimos usar esta herramienta?:** Para desacoplar el flujo de los manejadores de clic (manejar_clic_izquierdo y manejar_clic_derecho) de la actualización visual directa, dejando que el cambio en el modelo dispare la sincronización.

* **Qué parte de la respuesta aceptamos tal cual:** Registrar el controlador con self.modelo.addObserver(self) en iniciar_juego, validar if tablero is not self.modelo: return dentro de doUpdate y delegar la actualización a _sincronizar_vista().

* **Qué parte corregimos o descartamos y por qué:** Conservamos intacta la lógica existente de _sincronizar_vista() (actualización de botones, detención del reloj y avisos de victoria o derrota) y solo retiramos las llamadas manuales duplicadas tras los clics.

### Caso 4: Error detectado en observer.py (IndentationError) y Pruebas con pytest
* **Prompt utilizado:** Salida de consola con IndentationError: expected an indented block after function definition on line 20 al ejecutar python -m src.main, y solicitud para instalar y correr pytest.

* **¿Por qué decidimos usar esta herramienta?:** Para diagnosticar rápido un error de sintaxis introducido al editar src/modelo/observer.py y verificar con pruebas unitarias que el patrón Observer funcionara junto con el resto del motor.

* **Qué parte de la respuesta aceptamos tal cual:** La instalación de pytest y la ejecución de la suite de pruebas (pytest), donde pasaron las 70 pruebas del proyecto incluyendo tests/test_observer.py.

* **Qué parte corregimos o descartamos y por qué (fallo del modelo / edición manual):** Al editar src/modelo/observer.py se borró una línea dentro del método abstracto doUpdate de TableroObserver, dejando la clase siguiente sin bloque indentado previo. Lo detectamos al correr python -m src.main y lo corregimos restaurando la indentación y el cuerpo del método antes de reanudar las pruebas.

### Caso 5: Ejecución del proyecto en Linux con ChatGPT
* **Prompt utilizado (resumido):** Solicitamos ayuda para ejecutar el Buscaminas desde VS Code

* **¿Por qué decidimos usar esta herramienta?:** Para identificar cómo ejecutar el programa en nuestro entorno de desarrollo.

* **Qué parte de la respuesta aceptamos tal cual:** La recomendación de ejecutar el programa como módulo de Python desde la carpeta raíz del proyecto, utilizando `-m src.main`. .

* **Qué parte corregimos o descartamos y por qué:** Inicialmente, ChatGPT recomendó el comando `python -m src.main`, pero en Debian no funcionó porque el sistema no reconocía el comando `python`. Detectamos el problema al ejecutarlo en la terminal y obtener el mensaje `bash: python: orden no encontrada`. Para resolverlo activamos nuestro entorno virtual de Python. También documentamos en el README la alternativa de utilizar `python3`, que suele estar disponible en distribuciones de Linux.

* **Cómo comprobamos la solución:** Después de activar el entorno virtual pudimos ejecutar el Buscaminas y continuar con las pruebas de la interfaz.
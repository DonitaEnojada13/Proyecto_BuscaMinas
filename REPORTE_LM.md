# Reporte de Uso de Modelos de Lenguaje (REPORTE_LM)
**Equipo:** Omega Dinamita 3.0

## Modelo usado: Gemini.

## Razón de uso general: 
Utilizamos a Gemini como un "traductor arquitectónico". En lugar de pedirle que escribiera el código funcional del juego, le presentamos nuestra lógica base (pensada desde nuestra experiencia en Java) para que nos ayudara a mapearla hacia las mejores prácticas y sintaxis de Python, asegurando además que nuestros diagramas cumplieran con los principios de diseño exigidos por la rúbrica.

---

### Caso 1: Elección de Lenguaje y Paradigma

* **Prompt utilizado:** "Nos dejaron este proyecto, estábamos analizando qué paradigma usar... si usar Python para la lógica y tal vez otro lenguaje como Rust para la interfaz gráfica, o hacerlo en Java que ya conocemos pero sus interfaces son aburridas y largas de enlazar con JavaFX." (Resumido).
* **¿Por qué decidimos usar esta herramienta?:** Necesitábamos rebotar ideas sobre qué tecnología nos convenía más para cumplir con la rúbrica (que exige MVC y patrones Orientados a Objetos), buscando un balance entre aprendizaje de un nuevo lenguaje y eficiencia en el desarrollo.
* **Qué parte de la respuesta aceptamos tal cual:** La sugerencia de unificar el desarrollo en Python utilizando `Tkinter` para la vista gráfica, lo cual nos ahorró la complejidad de dependencias externas. También aceptamos la confirmación de que el paradigma forzoso debía ser el Orientado a Objetos (POO).
* **Qué parte corregimos o descartamos y por qué:** Descartamos la idea inicial que teníamos de separar el proyecto en dos lenguajes distintos (lógica en Python y vista en Rust), ya que el modelo nos hizo notar que mantener la sincronía del MVC y los patrones de diseño sería innecesariamente complejo en un entorno multilenguaje.

### Caso 2: Definición de Estados y Lógica del Tablero

* **Prompt utilizado:** "Yo había pensado en hacer la colocación de minas aleatoria usando algo como punto random... Y para los clics hacer una lista de arreglos para identificar cuál ya se usó y no pueda volver a dar clic ahí."
* **¿Por qué decidimos usar esta herramienta?:** Para pulir nuestra lógica matemática de matrices antes de empezar a programar, validando si el uso de listas en Python nos daría la misma eficiencia de acceso directo que los arreglos en Java.
* **Qué parte de la respuesta aceptamos tal cual:** La implementación de una clase tipo `Enum` para los tres estados exactos de una casilla (Cubierta, Descubierta, Con Bandera), eliminando el uso de booleanos sueltos que generaban ambigüedad. También aceptamos la estructura base para el patrón `TableroFactory` para manejar las dificultades.
* **Error del modelo / Malentendido y cómo lo detectamos:** Al discutir las dimensiones del tablero, pensábamos en proponer medidas personalizadas (ej. 3x3, 5x5, 8x8). El modelo en un inicio nos siguió la corriente, pero detectamos (apoyándonos en el documento del proyecto) que las instrucciones exigen estrictamente los niveles clásicos (9x9, 16x16, 16x30). Corregimos el rumbo para apegarnos a los requisitos funcionales del profesor.

### Caso 3: Transformación del Diagrama al Modelo MVC

* **Prompt utilizado:** "Mira, un compañero hizo este borrador de diagrama de flujo... ¿cómo lo podemos estructurar correctamente para que muestre el MVC y los patrones de diseño?"
* **¿Por qué decidimos usar esta herramienta?:** Teníamos un mapa de cómo fluían las pantallas del juego, pero necesitábamos convertirlo en un Diagrama de Clases formal (como lo pide la rúbrica), asegurando que el Modelo y la Vista estuvieran completamente aislados.
* **Qué parte de la respuesta aceptamos tal cual:** El uso de sintaxis de Mermaid para generar el diagrama visual. Aceptamos la división estricta en tres grandes bloques (Modelo, Vista, Controlador) y la integración de las clases `Temporizador` y `TableroFactory` dentro del esquema visual para justificar los patrones ante la evaluación.

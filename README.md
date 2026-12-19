# Chuchi y Pipa · El jardín de los dos

Abre [el juego en el móvil](https://ruben-arconada.github.io/chuchi-y-pipa/) o usa [index.html](index.html) en un navegador moderno. Gira el teléfono y toca **Ampliar** para leer con la letra más grande.

## En el iPhone

En Safari, toca **Compartir → Añadir a pantalla de inicio**, activa **Abrir como app web** y pulsa **Añadir**. Abre el nuevo icono con conexión la primera vez para que se guarden el juego y las voces. Luego podrás jugar sin red mientras el dispositivo conserve esa copia. Cada teléfono guarda su propia partida. [Guía de Apple](https://support.apple.com/es-es/guide/iphone/iphea86e5236/ios).

Chuchi y Pipa saludan al abrir el juego. Si el navegador espera un toque, pulsa el corazón **Saludo** para oír a los dos. En el jardín puedes tocar a cada hermano para escuchar su voz. **Sonido** activa el silencio y detiene la lectura.

## Mi ordenador

La página se abre en el jardín. Toca la casita de la esquina superior izquierda para abrir **Mi ordenador**. La primera página tiene **Chuchi y Pipa** y **Calculadora**. Las flechas de los lados llevan a la segunda página, con las letras de **A leer** y el libro de **Cuentos**. La tercera página tiene el ábaco de **A contar**. Los puntos de abajo indican en qué página estás. También funcionan las flechas del teclado.

Al salir de una aplicación, el juego queda en pausa, incluso a mitad de un lanzamiento. Los cálculos y la acción en curso se conservan mientras sigas en la página. Al recargar se recupera el progreso guardado al terminar los juegos.

La calculadora admite suma, resta, multiplicación, división, coma decimal y teclado. Pulsa **⌫** para corregir y **C** para empezar de nuevo. Calcula de izquierda a derecha, como una calculadora de bolsillo. Muestra hasta diez caracteres y redondea los resultados para que quepan.

El marco reproduce las dos orejas de Chuchi a la izquierda y las dos de Pipa a la derecha. En móviles, la huella y la flor pasan abajo para ampliar el área de juego. **Ampliar** oculta el marco y mantiene la casita en pantalla. En móviles y tabletas en horizontal, el botón de tres rayas de la derecha abre **Opciones**. Ahí están el saludo, la ayuda, el sonido, las pruebas y la opción de salir de la vista ampliada.

## A contar

Desde la primera página del menú, toca la flecha izquierda para llegar al ábaco. Hay seis ejercicios de contar, seis sumas y seis restas hasta diez. Para sumar, cuenta los dos grupos de dibujos juntos. Para restar, cuenta los que quedan sin tachar. A veces no queda ninguno.

Toca uno de los dos números. Puedes volver a intentarlo sin límite y cambiar de ejercicio con las flechas cuando quieras. Al volver, encontrarás el último ejercicio que abriste. Se puede jugar sin reloj ni puntuación.

## A leer

Lee la palabra y toca uno de los dos dibujos. Si dudas, **Sílabas** separa la palabra en colores, como **lu · na**. En las palabras de una sola sílaba, **Letras** permite ver cada letra. Toca **Juntar** para volver a la palabra entera. **Aa** cambia entre mayúsculas y minúsculas.

Puedes probar todas las veces que quieras. Al acertar, Chuchi y Pipa aparecen con una frase corta. Toca **Oír** para que uno de los hermanos te lea la palabra o la frase despacio. Puedes repetirla o jugar en silencio.

La flecha izquierda y **Siguiente** permiten recorrer las 18 palabras sin reloj ni puntuación. El navegador recuerda la última palabra y cómo te gusta verla. La partida del jardín se guarda por separado.

## Cuentos

Toca una portada para empezar. En **El barco**, Chuchi tiene miedo de soltar su barco de papel. En **Mi cohete**, Pipa va tras la Luna hasta que una luz se acerca a su nave. Cada uno cuenta su aventura en cinco páginas. En **El tesoro** se turnan durante doce páginas para descifrar un mapa con tu ayuda.

Cada página muestra la cara y el nombre de quien lee, un dibujo y un párrafo. Pipa lee las páginas impares de **El tesoro** y Chuchi, las pares. **Aa** cambia el tipo de letra tanto en los cuentos como en las palabras. **Oír** lee solo la página abierta. Toca **Siguiente** para avanzar o la flecha para volver atrás. **Cuentos** te devuelve a las portadas. Cada historia recuerda su página en este navegador. Al tocar **Fin** vuelve a estar lista para leer desde el principio.

## Una partida

Chuchi es un conejito rosa y Pipa es su hermana gatita. Cada uno tiene su voz y ambos pueden iniciar cada juego. Elige el orden de las actividades.

- **Abrazo.** En el jardín toca a un hermano y luego al otro, en cualquier orden y sin prisa. Se acercarán para abrazarse sin gastar corazones ni cambiar los recuerdos.
- **Merienda.** Toca a quien reparte y luego a su hermano. Al volver al jardín, toca al que recibió la fresa para que dé las gracias.
- **Pelota.** Toca al primero que lanza. Cuando se detenga la pelota, toca al que la tiene. Completa tres pases. Nadie pierde si tarda.
- **Mimos.** Elige a quién consolar. El otro propone una melodía. Toca a los hermanos en el orden de las caritas. Si te equivocas puedes repetir la secuencia sin perder corazones.

Cada actividad distinta da un corazón y hace crecer la planta. Al florecer, **Recuerdos** cuenta quién hizo qué ese día. Si repites una actividad antes de terminar el día se conserva el último reparto de papeles. **Otro día** cambia la flor y reinicia los tres retos. Hay tres flores y el contador vuelve al día 1 después del 99. El tiempo fuera del juego no tiene consecuencias.

El navegador guarda el día, los corazones y los papeles de cada hermano al terminar una actividad. Al recargar se vuelve al jardín. No hay cuentas ni conexión con un servidor. El guardado depende del almacenamiento del navegador y puede cambiar si mueves el HTML o usas otra dirección. **Pruebas** permite borrar el progreso con confirmación.

## Simulador

**Pruebas** permite marcar las zonas activas, cambiar el intervalo de animación y añadir retardo entre soltar y ejecutar. Los valores son escenarios de prueba. Los botones del marco son solo para la web. El juego entero cabe dentro del rectángulo de 480 × 272. [Notas de hardware y validación](DWIN.md).

## Archivos de trabajo

- `src/desktop.js` describe las aplicaciones y las teclas. `src/calc.js` calcula los resultados. Ejecuta `node src/calc.test.cjs` para comprobarlos.
- `src/count.js` contiene los 18 ejercicios. Ejecuta `node src/count.test.cjs` para comprobar los resultados y reintentos.
- `src/reading.js` contiene las palabras, las frases y las reglas de lectura. `src/reading_art.py` dibuja las ilustraciones. Ejecuta `node src/reading.test.cjs` para probar las fichas y las zonas táctiles.
- `src/stories.js` contiene los cuentos y el guardado de página. `src/story_art.py` dibuja las escenas. Para probar la lectura de cuentos en Chrome usa `playwright-cli run-code --filename tests/stories.js` en la sesión de prueba descrita abajo.
- `src/game.js` contiene las reglas por turnos y el mapa táctil. `src/web.js` se encarga de la entrada, los gráficos, el guardado y el sonido web.
- `src/art.py` dibuja el escenario, los personajes y sus poses. `src/build.py` genera el HTML y los recursos de entrada para el editor. `src/catalog.js` enumera las etiquetas de pantalla.
- `dwin-src/` contiene BMP y WAV sin compilar. **No copiar a la microSD.**
- `node src/test.cjs` prueba 192 partidas con los seis órdenes de actividades, dos opciones de protagonista por actividad y cuatro días de referencia. Incluye errores, reintentos, repeticiones, límites de las zonas y recuerdos.

Para regenerar los archivos hacen falta Node.js, Python 3 con Pillow y una tipografía redondeada local. Ejecuta `python3 src/build.py` desde esta carpeta. De forma predeterminada usa Arial Rounded Bold en macOS. Se puede indicar otra fuente TTF mediante la variable de entorno `PIPA_FONT`. Jugar no requiere instalar nada.

El HTML incluye todas las ilustraciones y voces y puede abrirse como archivo. La instalación web en GitHub Pages también usa `manifest.webmanifest`, `icons/` y `sw.js` bajo `/chuchi-y-pipa/`. Al compilar, `src/app_icon.py` dibuja el icono y `src/worker.js` recibe una versión nueva si cambia el contenido.

Para repetir las comprobaciones de pantalla, sirve la carpeta superior en localhost y abre la ruta `/chuchi-y-pipa/` con Playwright CLI en una sesión nueva de Chrome. Crea `output/playwright` y ejecuta `playwright-cli run-code --filename tests/install.js`. Repite con `count.js`, `landscape.js`, `stories.js`, `reading.js`, `desktop.js`, `hug.js`, `round.js` y `touch.js` de la misma carpeta. La prueba de instalación decodifica cada MP3, simula el bloqueo inicial del sonido y abre el juego sin conexión. Las pruebas de lectura comprueban qué audio se reproduce y cuándo se detiene.

## Voces de los personajes

Los 61 MP3 de `voices/` se incluyen en el HTML y se reproducen sin servicios de voz en el teléfono. Creamos las dos voces infantiles sintéticas con [Qwen3-TTS VoiceDesign](https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-4bit). Las dos muestras originales en `src/speakers/` son las referencias de cada personaje. Usamos [Qwen3-TTS Base](https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-Base-4bit) para interpretar los textos en castellano con esas voces. Cada página se lee de principio a fin, con sus pausas naturales.

Para modificar un texto, edita `src/dialogue.js`, `src/reading.js` o `src/stories.js`. Los pasos siguientes sirven para grabar nuevos audios en un Mac con Apple Silicon. Para jugar o recompilar con los MP3 ya incluidos basta con las instrucciones anteriores.

1. Prepara Python 3.12 con `mlx-audio==0.6.12`, NumPy y SciPy. Instala FFmpeg. Descarga el modelo Base de 4 bits indicado arriba en `output/natural/base/`, incluida la carpeta `speech_tokenizer`.
2. Ejecuta `python3 src/make_voices.py tesoro-9` para preparar una página. Sin identificadores se generan todas las tomas. Al generar un saludo se preparan ambos turnos.
3. Escucha el WAV en `output/natural/takes/`. Para probar otra interpretación usa por ejemplo `python3 src/make_voices.py --seed 35 tesoro-9`.
4. Usa `python3 src/make_voices.py --accept tesoro-9` para pasar la toma elegida a MP3 y actualizar `voices/lines.json`. Ejecuta `python3 src/build.py` para comprobar los textos y narradores y actualizar el HTML y la versión sin conexión.

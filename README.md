# Chuchi y Pipa · El jardín de los dos

Abre [el juego en el móvil](https://ruben-arconada.github.io/chuchi-y-pipa/) o usa [index.html](index.html) en un navegador moderno. El archivo funciona solo, incluso sin red. En un teléfono, gira la pantalla y elige **Ampliar**. Para una web estática basta con publicar ese archivo en la raíz del sitio. El resto del proyecto sirve para editar, probar y preparar la adaptación a la DWIN.

## Mi ordenador

La página se abre en el jardín. La casita de la esquina superior izquierda abre **Mi ordenador**. Toca **Chuchi y Pipa** o **Calculadora**. El juego queda en pausa, incluso a mitad de un lanzamiento. Los cálculos y la acción en curso se conservan mientras sigas en la página. Al recargar se recupera el progreso guardado al terminar los juegos.

La calculadora admite suma, resta, multiplicación, división, coma decimal y teclado. Pulsa **⌫** para corregir y **C** para empezar de nuevo. Calcula de izquierda a derecha, como una calculadora de bolsillo. Muestra hasta diez caracteres y redondea los resultados para que quepan.

El marco reproduce las dos orejas de Chuchi a la izquierda y las dos de Pipa a la derecha. En móviles, la huella y la flor pasan abajo para ampliar el área de juego. **Ampliar** oculta el marco y mantiene la casita en pantalla.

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
- `src/game.js` contiene las reglas por turnos y el mapa táctil. `src/web.js` se encarga de la entrada, los gráficos, el guardado y el sonido web.
- `src/art.py` dibuja el escenario, los personajes y sus poses. `src/build.py` genera el HTML y los recursos de entrada para el editor. `src/catalog.js` enumera las etiquetas de pantalla.
- `dwin-src/` contiene BMP y WAV sin compilar. **No copiar a la microSD.**
- `node src/test.cjs` prueba 192 partidas con los seis órdenes de actividades, dos opciones de protagonista por actividad y cuatro días de referencia. Incluye errores, reintentos, repeticiones, límites de las zonas y recuerdos.

Para regenerar los archivos hacen falta Node.js, Python 3 con Pillow y una tipografía redondeada local. Ejecuta `python3 src/build.py` desde esta carpeta. De forma predeterminada usa Arial Rounded Bold en macOS. Se puede indicar otra fuente TTF mediante la variable de entorno `PIPA_FONT`. Jugar no requiere instalar nada.

Para repetir las comprobaciones en Chrome, sirve la página en localhost y ábrela con Playwright CLI en una sesión nueva. Crea la carpeta `output/playwright` y ejecuta `playwright-cli run-code --filename tests/desktop.js`, `playwright-cli run-code --filename tests/hug.js`, `playwright-cli run-code --filename tests/round.js` y después `playwright-cli run-code --filename tests/touch.js`. Empieza con una partida nueva. Los recorridos de escritorio y de tacto utilizan la emulación táctil de Chromium.

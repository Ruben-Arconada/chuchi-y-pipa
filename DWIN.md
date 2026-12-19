# Adaptación a DWIN DMT48270C043_06WT

**Estado actual.** Prototipo web probado en Chrome. Sin acceso eléctrico a la placa, sin lectura de versión, sin escritura y sin paquete de instalación. El HTML utiliza JavaScript y audio web. No se ejecuta en T5UID1.

## Qué se conoce

La [ficha del modelo WT, página 2](https://www.cedelettronica.com/it/media/product/documents/3c84dd3a-e53a-4cea-8ec9-414d36f2e2ef#page=2) especifica 480 × 272, área activa de 95,04 × 53,86 mm, 65 536 colores, táctil resistivo y T5UID1. La capacidad indicada es de 245 imágenes de pantalla y 128 KB de variables. Los iconos pequeños se empaquetan por separado y no requieren una página por pose.

La [guía T5UID1 v2.1, pp. 1–2](https://whiteelectronics.pl/img/cms/T5UID1ApplicationGuide.pdf#page=1) indica un ciclo DGUS de 40 ms, 25 ciclos por segundo. El refresco físico, la velocidad de actualización de los gráficos y la latencia táctil son magnitudes diferentes. No hay una cifra de FPS garantizados para esta escena ni de tiempo total desde que toca el dedo hasta que aparece el cambio.

La [página 6](https://whiteelectronics.pl/img/cms/T5UID1ApplicationGuide.pdf#page=6) describe TP_Status en 0x16 con un par X/Y y las fases de primer contacto, presión mantenida, levantamiento y reposo. Se usa solo un contacto. Al pulsar con dos dedos una superficie resistiva puede informar una posición distinta de la esperada. La web descarta el contacto secundario y no reproduce esa ambigüedad física.

## Diseño de la adaptación

- Fondo fijo 480 × 272. Usar iconos variables para las poses, la maceta, los indicadores, las instrucciones y los botones. Para la pelota y la fruta, precalcular los pasos del arco y mover el icono o usar una secuencia en un rectángulo acotado. Evitar decodificar una pantalla completa por fotograma.
- Intervalo inicial de 120 ms por paso, equivalente a tres ciclos nominales. Ensayar también 160 y 200 ms. Los 0, 40, 120 y 240 ms adicionales del simulador se aplican al soltar. No simulan el muestreo interno del panel ni la respuesta del cristal.
- Una acción por pulsación y liberación en la misma zona. Sin repetición automática, arrastre, combinaciones simultáneas ni plazos de reacción. Las instrucciones y las caritas permiten jugar sin altavoz.
- Las coordenadas de la siguiente tabla parten de la esquina superior izquierda. Los botones miden unos 30 × 9,9 mm en el área activa. Activar solo las zonas válidas según la fase de juego.

| Entrada | X | Y | Ancho | Alto |
|---|---:|---:|---:|---:|
| 0 · Chuchi | 52 | 58 | 140 | 152 |
| 1 · Pipa | 288 | 58 | 140 | 152 |
| 2 · Izquierda | 6 | 216 | 152 | 50 |
| 3 · Centro | 164 | 216 | 152 | 50 |
| 4 · Derecha | 322 | 216 | 152 | 50 |
| 5 · Planta | 202 | 108 | 76 | 100 |

## Casa y memoria

La puerta **Casa** aparece en las escenas de reposo y las habitaciones. `casa_xywh` es un catálogo de zonas reutilizadas. Solo se habilita el subconjunto de `controls()` en `src/care.js`. Los fondos interiores se componen con los personajes, las prendas y los objetos por separado. Para cada hermano guardar conjunto, color de ropa, pelo, último alimento, peluche y sueño. Conservar también el último lugar de juego. El sueño únicamente termina por decisión expresa, incluso después de reiniciar.

La bañera reutiliza el fondo del baño y los efectos del juego. En cada paso se espera un toque. El salto del patito es independiente y no cambia el paso. La toalla se dibuja sobre el personaje sin modificar su ropa guardada.

El [informe de ocupación](OCUPACION.md) se actualiza al preparar la web. Los cálculos de [espacio](ESPACIO.md) son estimaciones, pendientes de convertir las bibliotecas, comprobar direcciones de bloques, medir el paquete en su microSD y probar imagen y sonido en la placa. Los nueve dibujos del baño se añaden después de los 454 gráficos anteriores para conservar sus identificadores.

## Menú, calculadora y lectura

La casita ocupa el rectángulo (2, 2, 48, 50) en las seis aplicaciones. Al abrir el menú se suspende la actividad del jardín. `dwin-src/mapa.json` incluye la casita, los accesos del menú, las flechas y las teclas en `inicio_xywh`, `menu_xywh`, `flechas_xywh` y `calculadora_xywh`. Agrupar los accesos por orden según `por_pagina`. Solo se activan los de la página visible, pues comparten coordenadas entre páginas. El marco con orejas queda fuera de los 480 × 272 píxeles.

En **A contar**, `contar_xywh` describe las flechas y las dos respuestas. `ejercicios` incluye el dibujo, las cantidades y las opciones de cada ejercicio. La web muestra dos grupos para la suma y tacha los dibujos que se quitan en la resta.

En **Cuentos**, `portadas_xywh` y `cuentos` describen seis portadas distribuidas de tres en tres mediante `estantes_xywh`, los párrafos y las ilustraciones. Con un cuento abierto se reutilizan las zonas de lectura salvo `left` y `right`. El botón `split` vuelve a las portadas. La adaptación física requiere componer las líneas, implementar la navegación y guardar una página por cuento.

En **A leer**, `lectura_xywh` contiene las áreas táctiles y `lecturas` incluye palabras, sílabas y frases. Los dibujos se identifican con el prefijo `pic_` y la palabra. Tras el acierto se desactivan los dos dibujos hasta cambiar de palabra. Queda por implementar el texto, el cambio entre mayúsculas y minúsculas, la separación por sílabas y la lógica de `src/reading.js` en la pantalla física.

Las voces de la web están en `voices/` y el texto y el narrador de cada pista en `voices/lines.json`. Para reutilizarlas en el dispositivo hay que verificar la salida de audio, el formato de reproducción y la memoria disponible. Los MP3 son recursos web, pendientes de adaptación al equipo.

Las imágenes del menú y del teclado están preparadas como recursos de entrada. La expresión y el resultado se dibujan en tiempo real en el navegador. La adaptación física necesita campos de texto, los signos, la coma decimal y los mensajes de error. Falta trasladar al dispositivo la lógica de `src/calc.js`, la navegación y la pausa. El contador de día en la web reutiliza el rótulo original sin el sol para dejar espacio a la casita.

## Recursos y lógica pendientes de integrar

`dwin-src/mapa.json` identifica los BMP por su nombre lógico y contiene las zonas de entrada. El 000 es el fondo. Los demás son entradas para construir bibliotecas de iconos, incluidos rótulos rasterizados en español. La paleta es RGB565 almacenada como BMP de 24 bits. El negro puro marca el exterior de los iconos. Verificar el recorte y la transparencia tras la conversión. Los cinco WAV son PCM mono a 32 kHz y 16 bits. Los números de estos archivos son internos del borrador y no reservan direcciones de memoria.

En el editor de DGUS hay que generar la biblioteca de iconos, los controles de pantalla, los eventos y los valores iniciales. Comprobar la ocupación final de recursos, incluidas las áreas compartidas con audio. Consultar la [guía, páginas 3–4 y 10](https://whiteelectronics.pl/img/cms/T5UID1ApplicationGuide.pdf#page=10). El archivo de estados en JavaScript es la referencia para implementar la lógica en DWIN OS si la versión instalada lo permite, o en un controlador UART externo. Aún no se ha determinado si hace falta ese controlador.

El guardado mínimo consiste en el día y dos máscaras de tres bits. El bit 0 corresponde a la merienda, el 1 a la pelota y el 2 a los mimos. Una máscara indica los juegos completados y la otra quién repartió, lanzó o recibió mimos. En la segunda, cero significa Chuchi y uno Pipa. No escribir memoria permanente en cada fotograma.

## Verificación física antes de afirmar compatibilidad

1. Confirmar conector, alimentación y polaridad por separado. Identificar versiones GUI y OS y conseguir una vía de restauración verificada para la pantalla original de Creality antes de cualquier escritura. No suponer que la microSD permite extraer una copia completa.
2. Una vez garantizada la recuperación, validar una escena mínima con ambos hermanos, botones y una secuencia de prueba con pasos numerados. Confirmar orientación, bordes, contraste, transparencia y sincronía del audio si hay altavoz.
3. Grabar el dedo y la pantalla juntos a 120 o 240 fps. Medir por separado contacto a realce y liberación a resultado. Usar 1000 × fotogramas transcurridos / fps de la cámara. Hacer al menos 30 repeticiones en reposo y durante un pase. Anotar mediana, percentil 95, toques perdidos y duplicados. Probar también pulsaciones largas y deslizamientos fuera del botón.
4. Filmar una secuencia continua de 10 segundos con contador de pasos visible. Contar los cambios distintos realmente mostrados y dividir por 10. Detectar saltos o pausas. Ajustar la cadencia si el panel pierde pasos y repetir la ronda completa.

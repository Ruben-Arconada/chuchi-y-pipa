# Cuánto cabe en la pantalla y en la tarjeta

La microSD sirve para **instalar** los archivos en la pantalla. La DWIN guarda las imágenes y el audio en su propia memoria. Una tarjeta más grande dejaría más sitio para llevar archivos, pero el límite de reproducción interna seguiría igual. El juego del móvil corre en el navegador y necesita una adaptación a DGUS para funcionar en la pantalla de la impresora.

## Cómo actualizar las cifras

Después de generar la web y los recursos con `src/build.py`, se puede medir esta versión desde la carpeta del proyecto con Python 3.8 o posterior. El cálculo es de solo lectura y funciona sin conectar la pantalla.

```sh
python3 src/espacio.py
python3 src/espacio.py --json
```

Si hay una medición de la tarjeta, `--libres-mib` acepta su **espacio libre actual**. Al disponer del directorio compilado, `--paquete` calcula la ocupación de sus propios archivos. Este ejemplo supone 512 MiB libres y un paquete ya generado.

```sh
python3 src/espacio.py --libres-mib 512 --paquete ./DWIN_SET
```

Un MiB son 1 048 576 bytes. El dato de capacidad que figura en la tarjeta incluye espacio ocupado. Sin una medición, el saldo queda sin determinar.

## Qué cuenta el informe

| Medida | Cálculo y límites |
|---|---|
| Web | Se suman el HTML, el servicio de acceso sin conexión, el manifiesto y sus iconos. El HTML ya contiene las voces y los dibujos. Las cifras excluyen la compresión de red y la gestión de caché del navegador. |
| Fondos | Cada BMP del catálogo de 480 × 272 ocupa una posición de referencia. Se usa el máximo de 245 de la [ficha de la DMT48270C043_06WT, pág. 2](https://www.cedelettronica.com/it/media/product/documents/3c84dd3a-e53a-4cea-8ec9-414d36f2e2ef#page=2), más conservador que el valor genérico de la plataforma. |
| Iconos | Las demás imágenes se cuentan a dos bytes por píxel RGB565. El archivo ICO definitivo puede variar por cabeceras, alineación y compresión. Las variantes dibujadas al vuelo en el navegador pueden requerir recursos adicionales en la DWIN. |
| Audio | Se calcula la duración de cada MP3 del catálogo de voces, descontando el relleno de codificación. Se estima su conversión a WAV PCM mono de 32 kHz y 16 bits, con 44 bytes de cabecera. Se añaden los WAV de efectos. Cada pista se redondea por separado al siguiente bloque de 128 KiB. |
| Tarjeta | Antes de compilar se suman los BMP de origen y los WAV estimados, redondeando cada archivo a unidades de 4 KiB. La cifra sirve para planificar. Faltan, entre otros, las fuentes y los controles, y los iconos se empaquetarán de otro modo. Al indicar un paquete se miden directamente sus archivos, con el mismo redondeo y sin contar directorios. |

## Por qué importa el audio

La [guía DWIN T5UID1 v2.1, págs. 1 y 10](https://whiteelectronics.pl/img/cms/T5UID1ApplicationGuide.pdf#page=10) reserva 64 MiB a fuentes y recursos. Los 32 MiB finales se comparten con el audio. Una opción es concentrar iconos, fuentes y controles en la primera mitad para dejar hasta **256 bloques** a las voces y efectos. Hay que respetar las posiciones fijas de los archivos de control y comprobar el mapa de memoria al compilar.

Cada segundo de audio mono ocupa 64 000 bytes. En un bloque caben 2,048 segundos de muestras. Un efecto de medio segundo y uno de dos segundos consumen un bloque cada uno. Una frase de tres segundos necesita dos bloques consecutivos. Por eso cada cuento adicional se presupuesta página a página. La [orden de reproducción, pág. 7](https://whiteelectronics.pl/img/cms/T5UID1ApplicationGuide.pdf#page=7) usa el bloque inicial y el número de bloques que debe reproducir.

El margen indicado supone una zona de audio disponible por completo. Si se agota, se pueden recortar silencios, evitar duplicar el saludo completo y sus dos partes o trasladar las voces a un reproductor externo con almacenamiento propio. Las prendas y colores se pueden organizar por capas para reducir la cantidad de imágenes.

## Comprobaciones antes de instalar

- La [guía de la interfaz SD, pág. 10](https://whiteelectronics.pl/img/cms/T5UID1ApplicationGuide.pdf#page=10) documenta SD y SDHC en FAT32 con unidades de 4 KiB. El formato microSDHC corresponde a tarjetas de más de 2 GB y hasta 32 GB según la [SD Association](https://www.sdcard.org/developers/sd-standard-overview/capacity-sd-sdhc-sdxc-sduc/). Conviene confirmar la tarjeta concreta con la revisión de la placa.
- La ficha WT contempla conexión de altavoz. Queda por comprobar el altavoz, la configuración de audio y la versión de la placa recuperada de la impresora. Las pruebas deben incluir una frase de varios bloques, un sonido corto y la respuesta a los toques mientras suena la voz.
- Antes de escribir en la pantalla hace falta validar la recuperación del sistema original y probar la adaptación descrita en [DWIN.md](DWIN.md). Los originales de `dwin-src/` son material de trabajo. El saldo de memoria por sí solo no confirma la fluidez, la reproducción ni la compatibilidad del programa.

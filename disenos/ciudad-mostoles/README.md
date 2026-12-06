# Ciudad de Móstoles FS · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
azul con pinstripes blancos y blanca con pinstripes negros. Sin textos de
patrocinio.

## Primera equipación · Azul de Móstoles

- Base: `#0057B8`.
- Vivos: `#FFFFFF`.
- Detalle: `#101820`.
- Pantalón: azul `#0057B8`.
- Medias: azules con banda blanca.
- Diseño: pinstripes verticales en el pecho, cuello en V y puños blancos,
  costados marcados y escudo en el pecho.
- Patrón de juego: `mostoles1`.

## Segunda equipación · Blanca de Móstoles

- Base: `#F7F7F7`.
- Vivos: `#101820`.
- Detalle: `#FFFFFF`.
- Pantalón: negro `#101820`.
- Medias: blancas con banda negra.
- Diseño: misma gráfica de pinstripes en negro, cuello en V y puños negros,
  pantalón negro y medias blancas.
- Patrón de juego: `mostoles2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `mostoles-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/mostoles-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `mostoles1` y `mostoles2` están añadidos a `index.html` y la ficha
`equipaciones` de Ciudad de Móstoles FS está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

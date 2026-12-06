# Gràcia FS · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
naranja con pinceladas negras y blanca con remates azul marino. Sin textos de
patrocinio.

## Primera equipación · Taronja de Gràcia

- Base: `#F26A1B` (taronja).
- Grafismo: `#1B1B1B` (negre).
- Vivos: `#121212` (negre).
- Pantalón: negro `#121212`.
- Medias: negras con banda naranja.
- Diseño: cuerpo naranja recorrido por pinceladas negras, cuello y puños negros.
- Patrón de juego: `gracia1`.

## Segunda equipación · Blanc de Gràcia

- Base: `#FFFFFF` (blanc).
- Vivos: `#1C3F7A` (blau marí).
- Detalle: `#1D4ED8` (blau).
- Pantalón: negro `#121212`.
- Medias: azules con banda blanca.
- Diseño: cuerpo blanco con cuello y puños azul marino, costuras y bajos a juego.
- Patrón de juego: `gracia2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `gracia-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/gracia-crest.png`: escudo usado en el montaje.
- `assets/gracia-crest.svg`: fuente editable del escudo.

## Integración en el juego

Los patrones `gracia1` y `gracia2` están añadidos a `index.html` y la ficha
`equipaciones` de Gràcia Futbol Sala está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

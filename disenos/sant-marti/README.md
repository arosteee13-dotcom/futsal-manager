# Acció Sant Martí · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
amarilla con cuello de pico y puños negros, y rosa con el mismo remate negro.
Sin textos de patrocinio.

## Primera equipación · Groc de Sant Martí

- Base: `#F6C500` (groc).
- Vivos: `#121212` (negre).
- Detalle: `#FFFFFF` (blanc).
- Pantalón: negro `#121212`.
- Medias: negras con banda groc.
- Diseño: cuerpo liso groc, cuello de pico negro y puños negros con filo groc.
- Patrón de juego: `santmarti1`.

## Segunda equipación · Rosa de Sant Martí

- Base: `#EE4D7F` (rosa).
- Vivos: `#121212` (negre).
- Detalle: `#F6C500` (groc).
- Pantalón: negro `#121212`.
- Medias: negras con banda rosa.
- Diseño: cuerpo rosa con cuello de pico y puños negros, costuras y bajos en negro.
- Patrón de juego: `santmarti2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `sant-marti-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/sant-marti-crest.png`: escudo usado en el montaje.
- `assets/sant-marti-crest.svg`: fuente editable del escudo.

## Integración en el juego

Los patrones `santmarti1` y `santmarti2` están añadidos a `index.html` y la
ficha `equipaciones` de Acció Sant Martí está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

# Les Corts · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
verde con finas líneas amarillas y cuello polo blanco, y gris con remates
negros. Sin textos de patrocinio.

## Primera equipación · Verd de Les Corts

- Base: `#0F7A3D` (verd).
- Líneas: `#F2D21F` (groc).
- Detalle: `#FFFFFF` (blanc).
- Pantalón: negro `#121212`.
- Medias: verdes con banda verde oscura.
- Diseño: cuerpo verde con finas líneas horizontales amarillas, cuello polo blanco con botonadura.
- Patrón de juego: `lescorts1`.

## Segunda equipación · Gris de Les Corts

- Base: `#C4C4C4` (gris).
- Vivos: `#121212` (negre).
- Detalle: `#FFFFFF` (blanc).
- Pantalón: negro `#121212`.
- Medias: blancas con banda negra.
- Diseño: cuerpo gris con cuello y puños negros, costuras y bajos en negro.
- Patrón de juego: `lescorts2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `les-corts-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/les-corts-crest.png`: escudo usado en el montaje.
- `assets/les-corts-crest.svg`: fuente editable del escudo.

## Integración en el juego

Los patrones `lescorts1` y `lescorts2` están añadidos a `index.html` y la
ficha `equipaciones` de AE Les Corts FS está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

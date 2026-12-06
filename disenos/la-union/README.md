# CFS La Unión Futsal · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
celeste con mangas marinas y amarilla con mangas negras. Sin textos de
patrocinio.

## Primera equipación · Celeste de La Unión

- Base: `#5CB3E8`.
- Vivos: `#101820` (marino).
- Detalle: `#FFFFFF`.
- Pantalón: marino `#101820`.
- Medias: marinas con banda celeste.
- Diseño: mangas y cuello marinos, cuerpo celeste limpio y filo blanco en
  el raglán.
- Patrón de juego: `launion1`.

## Segunda equipación · Amarillo de La Unión

- Base: `#FFD200`.
- Vivos: `#101820` (negro).
- Detalle: `#5CB3E8` (celeste).
- Pantalón: negro `#101820`.
- Medias: negras con banda amarilla.
- Diseño: mangas y cuello negros, cuerpo amarillo limpio y filo celeste.
- Patrón de juego: `launion2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `la-union-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/la-union-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `launion1` y `launion2` están añadidos a `index.html` y la ficha
`equipaciones` de CFS La Unión Futsal está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

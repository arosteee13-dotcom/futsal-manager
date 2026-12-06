# Cerdanyola FC · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
verde con mangas blancas y naranja con remates negros. Sin textos de
patrocinio.

## Primera equipación · Verd de Cerdanyola

- Base: `#0B6B3D` (verd).
- Vivos: `#FFFFFF` (blanc).
- Detalle: `#F2571F` (taronja).
- Pantalón: verd `#0B6B3D`.
- Medias: verdes con banda blanca.
- Diseño: cuerpo verd con mangas blancas, cuello blanco y puños con fil verd.
- Patrón de juego: `cerdanyola1`.

## Segunda equipación · Taronja de Cerdanyola

- Base: `#F2571F` (taronja).
- Vivos: `#121212` (negre).
- Detalle: `#FFFFFF` (blanc).
- Pantalón: negro `#121212`.
- Medias: negras con banda taronja.
- Diseño: cuerpo taronja con cuello y puños negros, costuras y bajos en negro.
- Patrón de juego: `cerdanyola2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `cerdanyola-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/cerdanyola-crest.png`: escudo usado en el montaje.
- `assets/cerdanyola-crest.svg`: fuente editable del escudo.

## Integración en el juego

Los patrones `cerdanyola1` y `cerdanyola2` están añadidos a `index.html` y la
ficha `equipaciones` de Cerdanyola está en `datos/futsal.json`. El generador
`datos/generar.py` incluye la misma definición para futuras regeneraciones.

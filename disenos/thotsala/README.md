# Thotsala · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
conjunto negro completo y camiseta roja con mangas negras. Sin textos de
patrocinio.

## Primera equipación · Negre de Thotsala

- Base: `#101010` (negre).
- Detalle: `#FFFFFF` (blanc).
- Tono: `#2A2A2A` (negre fosc).
- Pantalón: negro `#101010`.
- Medias: negras con banda blanca.
- Diseño: conjunto negro con costados y costuras tonales, cuello y puños con filo blanco.
- Patrón de juego: `thotsala1`.

## Segunda equipación · Vermell de Thotsala

- Base: `#D81F26` (vermell).
- Vivos: `#121212` (negre).
- Detalle: `#FFFFFF` (blanc).
- Pantalón: negro `#121212`.
- Medias: negras con banda roja.
- Diseño: cuerpo rojo con mangas negras, cuello y puños negros con filo rojo.
- Patrón de juego: `thotsala2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `thotsala-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/thotsala-crest.png`: escudo usado en el montaje.
- `assets/thotsala-crest.svg`: fuente editable del escudo.

## Integración en el juego

Los patrones `thotsala1` y `thotsala2` están añadidos a `index.html` y la
ficha `equipaciones` de Thotsala está en `datos/futsal.json`. El generador
`datos/generar.py` incluye la misma definición para futuras regeneraciones.

# Badalona Futsal Iris · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
verde lima con grafismo marmolado oscuro y grana con grafismo rosa. Sin textos
de patrocinio.

## Primera equipación · Verd de Badalona

- Base: `#C9D84A` (verd lima).
- Grafismo: `#2F5F38` (verd fosc).
- Vivos: `#121212` (negre).
- Pantalón: marí `#14213D`.
- Medias: azul `#1D4ED8` con banda marí.
- Diseño: cuerpo lima recorrido por un marmolado verde oscuro, cuello y puños negros.
- Patrón de juego: `badalona1`.

## Segunda equipación · Grana de Badalona

- Base: `#7A1F3D` (grana).
- Grafismo: `#CD2F6A` (rosa).
- Vivos: `#121212` (negre).
- Pantalón: negro `#121212`.
- Medias: azules `#1D4ED8` con banda negra.
- Diseño: cuerpo grana con marmolado rosa, cuello y puños negros.
- Patrón de juego: `badalona2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `badalona-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/badalona-crest.png`: escudo usado en el montaje.
- `assets/badalona-crest.svg`: fuente editable del escudo.

## Integración en el juego

Los patrones `badalona1` y `badalona2` están añadidos a `index.html` y la
ficha `equipaciones` de Badalona Futsal Iris está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

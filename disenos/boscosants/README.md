# Boscosants FS · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
blanca con hombros y costados azules, y bordeus con mangas negras. Sin textos
de patrocinio.

## Primera equipación · Blanc de Boscosants

- Base: `#FFFFFF` (blanc).
- Vivos: `#1D4FA0` (blau).
- Detalle: `#0D2B5C` (blau fosc).
- Pantalón: blanco.
- Medias: blancas con banda azul.
- Diseño: cuerpo blanco con doble franja azul en los hombros, costados azules, cuello y puños azules.
- Patrón de juego: `boscosants1`.

## Segunda equipación · Bordeus de Boscosants

- Base: `#741E28` (bordeus).
- Vivos: `#121212` (negre).
- Detalle: `#A3223F` (bordeus clar).
- Pantalón: negro `#121212`.
- Medias: negras con banda bordeus.
- Diseño: cuerpo bordeus con mangas negras, cuello y puños negros.
- Patrón de juego: `boscosants2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `boscosants-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/boscosants-crest.png`: escudo usado en el montaje.
- `assets/boscosants-crest.svg`: fuente editable del escudo.

## Integración en el juego

Los patrones `boscosants1` y `boscosants2` están añadidos a `index.html` y la
ficha `equipaciones` de Boscosants FS está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

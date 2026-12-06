# CD Leganés FS · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
blanca con rojo y verde con blanco. Sin textos de patrocinio.

## Primera equipación · Blanco de Leganés

- Base: `#FFFFFF`.
- Vivos: `#D50032` (rojo).
- Detalle: `#0A1F44` (marino).
- Pantalón: rojo `#D50032`.
- Medias: blancas con banda roja.
- Diseño: cuello y puños rojos, costados rojos con costura tonal y escudo
  en el pecho.
- Patrón de juego: `leganes1`.

## Segunda equipación · Verde de Leganés

- Base: `#007A33`.
- Vivos: `#FFFFFF`.
- Detalle: `#D50032`.
- Pantalón: verde `#007A33`.
- Medias: blancas con banda verde.
- Diseño: cuello y puños blancos, costados blancos con costura tonal.
- Patrón de juego: `leganes2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `leganes-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/leganes-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `leganes1` y `leganes2` están añadidos a `index.html` y la ficha
`equipaciones` de CD Leganés FS está en `datos/futsal.json`. El generador
`datos/generar.py` incluye la misma definición para futuras regeneraciones.

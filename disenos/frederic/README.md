# Frederic Mistral · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
blanca con bandas roja y negra, y roja con mangas negras y costados blancos.
Sin textos de patrocinio.

## Primera equipación · Blanco de Collserola

- Base: `#FFFFFF`.
- Vivos: `#D50032` (rojo).
- Detalle: `#101820` (negro).
- Pantalón: negro `#101820`.
- Medias: blancas con banda roja.
- Diseño: bandas horizontal roja y negra, cuello negro y puños rojos.
- Patrón de juego: `frederic1`.

## Segunda equipación · Rojo de Collserola

- Base: `#D50032`.
- Vivos: `#101820` (negro).
- Detalle: `#FFFFFF`.
- Pantalón: negro `#101820`.
- Medias: negras con banda roja.
- Diseño: cuerpo rojo con mangas negras y paneles laterales blancos.
- Patrón de juego: `frederic2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `frederic-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/frederic-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `frederic1` y `frederic2` están añadidos a `index.html` y la
ficha `equipaciones` de Frederic Mistral está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

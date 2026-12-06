# Entrerríos Zaragoza · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de la referencia del club:
marino con rayas finas doradas y marfil con rayas marinas. Sin textos de
patrocinio.

## Primera equipación · Azul Marino

- Base: `#0A1F44`.
- Vivos: `#F2C230` (oro).
- Detalle: `#E87722` (naranja del escudo).
- Pantalón: marino `#0A1F44`.
- Medias: marinas con banda dorada.
- Diseño: rayas verticales finas en oro, cuello y puños dorados, costados
  marcados y escudo en el pecho.
- Patrón de juego: `entrerrios1`.

## Segunda equipación · Marfil Aragón

- Base: `#F4F1E8` (marfil).
- Vivos: `#0A1F44` (marino).
- Detalle: `#F2C230` (oro).
- Pantalón: marino `#0A1F44`.
- Medias: marfil con banda marina.
- Diseño: rayas verticales marinas sobre marfil, cuello y puños marinos con
  filo dorado.
- Patrón de juego: `entrerrios2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `entrerrios-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/entrerrios-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `entrerrios1` y `entrerrios2` están añadidos a `index.html` y la
ficha `equipaciones` de Entrerríos Zaragoza está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

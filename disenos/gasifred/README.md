# Gasifred Atlético · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
azul y rojo con cuello polo y paneles laterales blancos. Sin textos de
patrocinio.

## Primera equipación · Azul de Ibiza

- Base: `#0A5BC4`.
- Vivos: `#FFFFFF`.
- Detalle: `#F2C230` (amarillo del escudo).
- Pantalón: azul `#0A5BC4`.
- Medias: blancas con banda azul.
- Diseño: cuello polo blanco con abertura en V, paneles laterales curvos en
  blanco y puños blancos.
- Patrón de juego: `gasifred1`.

## Segunda equipación · Rojo de Ibiza

- Base: `#C8102E`.
- Vivos: `#FFFFFF`.
- Detalle: `#F2C230`.
- Pantalón: rojo `#C8102E`.
- Medias: blancas con banda roja.
- Diseño: mismo patrón que la primera, con cuello polo y paneles blancos.
- Patrón de juego: `gasifred2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `gasifred-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/gasifred-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `gasifred1` y `gasifred2` están añadidos a `index.html` y la
ficha `equipaciones` de Gasifred Atlético está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

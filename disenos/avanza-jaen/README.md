# CD Avanza Jaén · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
azul con vivos blancos y blanca con paneles azules. Sin textos de patrocinio.

## Primera equipación · Azul Avanza

- Base: `#0A58C8`.
- Vivos: `#FFFFFF`.
- Detalle: `#0B2A5B`.
- Pantalón: azul `#0A58C8`.
- Medias: azules con banda blanca.
- Diseño: cuello y puños blancos, raglán marcado, costados con línea blanca
  y escudo en el pecho.
- Patrón de juego: `avanza1`.

## Segunda equipación · Blanco Avanza

- Base: `#F7F8F7`.
- Vivos: `#0A58C8`.
- Detalle: `#0B2A5B`.
- Pantalón: azul `#0A58C8`.
- Medias: blancas con banda azul.
- Diseño: paneles azules en costados y bajo las mangas, cuello y puños azules,
  pantalón azul y medias blancas.
- Patrón de juego: `avanza2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `avanza-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/avanza-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `avanza1` y `avanza2` están añadidos a `index.html` y la ficha
`equipaciones` de CD Avanza Jaén está en `datos/futsal.json`. El generador
`datos/generar.py` incluye la misma definición para futuras regeneraciones.

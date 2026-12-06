# C.F.S. Ribera Navarra · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
naranja con pantalón negro y amarilla completa. Sin textos de patrocinio.

## Primera equipación · Naranja Navarra

- Base: `#F26A21`.
- Vivos: `#FFFFFF`.
- Detalle: `#101820` (negro).
- Pantalón: negro `#101820`.
- Medias: negras con banda naranja.
- Diseño: hombros blancos con líneas plateadas, cuello naranja y puños
  blancos, costados marcados y escudo en el pecho.
- Patrón de juego: `ribera1`.

## Segunda equipación · Amarillo Navarra

- Base: `#F5D21F`.
- Vivos: `#101820` (negro).
- Detalle: `#FFFFFF`.
- Pantalón: amarillo `#F5D21F`.
- Medias: amarillas con banda negra.
- Diseño: hombros y vivos negros sobre amarillo, cuello y puños negros.
- Patrón de juego: `ribera2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `ribera-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/ribera-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `ribera1` y `ribera2` están añadidos a `index.html` y la ficha
`equipaciones` de C.F.S. Ribera Navarra está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

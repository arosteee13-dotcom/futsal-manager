# Burela FS · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
naranja y negra, con cuello y puños blancos. Sin textos de patrocinio.

## Primera equipación · Naranja Atlántico

- Base: `#F26A21`.
- Vivos: `#101820` (negro).
- Detalle: `#FFFFFF`.
- Pantalón: naranja `#F26A21`.
- Medias: naranjas con banda negra.
- Diseño: hombros negros, cuello y puños blancos, costados marcados y escudo
  en el pecho.
- Patrón de juego: `burela1`.

## Segunda equipación · Negro Atlántico

- Base: `#101820`.
- Vivos: `#F26A21` (naranja).
- Detalle: `#FFFFFF`.
- Pantalón: negro `#101820`.
- Medias: negras con banda naranja.
- Diseño: hombros naranjas sobre negro, cuello y puños blancos.
- Patrón de juego: `burela2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `burela-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/burela-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `burela1` y `burela2` están añadidos a `index.html` y la ficha
`equipaciones` de Burela FS está en `datos/futsal.json`. El generador
`datos/generar.py` incluye la misma definición para futuras regeneraciones.

# Mataró Futsal · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
roja con costados marinos y negra con costados rojos. Sin textos de
patrocinio.

## Primera equipación · Rojo de Mataró

- Base: `#D50032`.
- Vivos: `#0A1F44` (marino).
- Detalle: `#F2C230` (amarillo).
- Pantalón: marino `#0A1F44`.
- Medias: blancas con banda marina.
- Diseño: cuello y costados marinos, cinta amarilla y roja en puños y bajo.
- Patrón de juego: `mataro1`.

## Segunda equipación · Negro de Mataró

- Base: `#101820`.
- Vivos: `#D50032` (rojo).
- Detalle: `#F2C230` (amarillo).
- Pantalón: negro `#101820`.
- Medias: negras con banda amarilla.
- Diseño: costados rojos y cuello a contraste, misma cinta catalana en puños
  y bajo.
- Patrón de juego: `mataro2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `mataro-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/mataro-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `mataro1` y `mataro2` están añadidos a `index.html` y la ficha
`equipaciones` de Mataró Futsal está en `datos/futsal.json`. El generador
`datos/generar.py` incluye la misma definición para futuras regeneraciones.

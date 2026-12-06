# CEFS Prosperitat · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
amarilla con mangas marinas y azul con mangas marinas. Sin textos de
patrocinio.

## Primera equipación · Amarillo de Prosperitat

- Base: `#FFD200`.
- Vivos: `#101820` (marino).
- Detalle: `#D50032` (rojo del escudo).
- Pantalón: marino `#101820`.
- Medias: marinas con banda amarilla.
- Diseño: mangas y cuello marinos, cuerpo amarillo limpio y filo amarillo
  en cuello, puños y costados.
- Patrón de juego: `prosperitat1`.

## Segunda equipación · Azul de Prosperitat

- Base: `#0057B8`.
- Vivos: `#101820`.
- Detalle: `#FFD200`.
- Pantalón: marino `#101820`.
- Medias: marinas con banda amarilla.
- Diseño: cuerpo azul con mangas y cuello marinos, mismo filo amarillo.
- Patrón de juego: `prosperitat2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `prosperitat-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/prosperitat-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `prosperitat1` y `prosperitat2` están añadidos a `index.html` y
la ficha `equipaciones` de CEFS Prosperitat está en `datos/futsal.json`. El
generador `datos/generar.py` incluye la misma definición para futuras
regeneraciones.

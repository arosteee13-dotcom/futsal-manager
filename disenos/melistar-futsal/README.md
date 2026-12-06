# Melistar Futsal · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
azul real con vivos dorados y blanca con bloques azules. Sin textos de patrocinio.

## Primera equipación · Azul Mediterráneo

- Base: `#0D3F9F`.
- Vivos: `#F2B21B` (oro).
- Detalle: `#FFFFFF`.
- Pantalón: azul `#0D3F9F`.
- Medias: azul con banda dorada.
- Diseño: ondas marinas tonales, cuello y puños dorados con filo blanco,
  costados azul marino y escudo en el pecho.
- Patrón de juego: `melistar1`.

## Segunda equipación · Blanco marfil

- Base: `#F4F5F1` (blanco marfil).
- Vivos: `#163D9E` (azul real).
- Detalle: `#D8A323` (oro).
- Pantalón: azul `#163D9E`.
- Medias: blancas con banda azul y filete dorado.
- Diseño: hombros y costados azules, raglán con filete dorado y textura
  gráfica muy sutil.
- Patrón de juego: `melistar2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `melistar-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/melistar-crest.png`: escudo usado en el montaje.

## Integración en el juego

Los patrones `melistar1` y `melistar2` están añadidos a `index.html` y la ficha
`equipaciones` de Melistar Futsal está en `datos/futsal.json`. El generador
`datos/generar.py` incluye la misma definición para futuras regeneraciones.

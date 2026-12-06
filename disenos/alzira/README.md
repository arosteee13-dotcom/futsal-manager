# Alzira FS · Equipaciones 2026/27

Diseño de primera y segunda equipación a partir de las referencias del club:
azul eléctrico con lima y blanca con negro. Sin textos de patrocinio.

## Primera equipación · Azul Eléctrico

- Base: `#0B4FA8`.
- Vivos: `#B6FF2E` (lima).
- Detalle: `#FFFFFF`.
- Pantalón: azul `#0B4FA8`.
- Medias: azules con banda lima.
- Diseño: grafismo vertical central en lima, cuello y puños lima, costados
  marcados y escudo en blanco sobre el pecho.
- Patrón de juego: `alzira1`.

## Segunda equipación · Blanco Nocturno

- Base: `#F7F7F5`.
- Vivos: `#101820` (negro).
- Detalle: `#B6FF2E` (lima).
- Pantalón: blanco `#F7F7F5`.
- Medias: blancas con banda negra.
- Diseño: grafismo vertical central en negro, cuello, puños y costados negros,
  pantalón blanco y medias a juego.
- Patrón de juego: `alzira2`.

## Archivos

- `equipaciones.html`: fuente vectorial de la lámina.
- `alzira-equipaciones.png`: presentación final 2200 × 1500 px.
- `assets/alzira-crest.png` y `assets/alzira-crest-white.png`: escudo en azul
  y en blanco.

## Integración en el juego

Los patrones `alzira1` y `alzira2` están añadidos a `index.html` y la ficha
`equipaciones` de Alzira FS está en `datos/futsal.json`. El generador
`datos/generar.py` incluye la misma definición para futuras regeneraciones.

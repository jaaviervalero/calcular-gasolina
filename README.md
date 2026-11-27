# ⛽ Gasolina entre Amigos

Calculadora de gastos de viaje en coche para ir con amigos:

- Origen y destino con **autocompletado** mientras escribes (y búsqueda a fondo si no sale), o 📍 tu ubicación actual → km y tiempo de la ruta en coche.
- **Varios coches**: si sois más que las plazas por coche (5 por defecto), calcula cuántos coches hacen falta y suma gasolina y peajes de todos.
- **Compartir el viaje**: enlace con todos los datos (se recalcula al abrirlo), botón de WhatsApp y resumen para copiar.
- Compara **ruta con peajes** vs **sin peajes** y te dice si compensa pagar según lo que valga tu tiempo (€/h).
- Peajes con las **tarifas 2026 de cada autopista** (AP-6, AP-9, AP-7, C-32, C-16, radiales…), prorrateadas por los km que haces; AP-68 gratis desde el 11/11/2026 salvo el tramo vasco. Puedes meter el precio exacto si lo sabes.
- Consumo, precio del combustible con **rango mínimo / actual / máximo**, ida y vuelta y **precio por persona**.
- **Precio medio de hoy en España** (gasolina 95, 98 o diésel) con datos oficiales del Ministerio, para rellenar los precios mínimo/medio/máximo automáticamente.
- **Gasolineras más baratas** cerca del origen o a lo largo de la ruta, en el mapa y con enlace para ir.

Página estática (un solo `index.html`), sin claves de API: rutas con Valhalla (FOSSGIS), búsqueda con Nominatim y mapa de OpenStreetMap.

## Despliegue
Se publica desde la rama `gh-pages`, que el workflow `.github/workflows/pages.yml` actualiza en cada push a `main`.

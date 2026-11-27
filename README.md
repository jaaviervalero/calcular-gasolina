# ⛽ Gasolina entre Amigos

Calculadora de gastos de viaje en coche para ir con amigos:

- Origen y destino → km y tiempo de la ruta en coche.
- Compara **ruta con peajes** vs **sin peajes** y te dice si compensa pagar según lo que valga tu tiempo (€/h).
- Peaje estimado por km de autopista de pago (o mete el precio real).
- Consumo, precio del combustible con **rango mínimo / actual / máximo**, ida y vuelta y **precio por persona**.
- **Precio medio de hoy en España** (gasolina 95, 98 o diésel) con datos oficiales del Ministerio, para rellenar los precios mínimo/medio/máximo automáticamente.
- **Gasolineras más baratas** cerca del origen o a lo largo de la ruta, en el mapa y con enlace para ir.

Página estática (un solo `index.html`), sin claves de API: rutas con Valhalla (FOSSGIS), búsqueda con Nominatim y mapa de OpenStreetMap.

## Despliegue
Se publica desde la rama `gh-pages`, que el workflow `.github/workflows/pages.yml` actualiza en cada push a `main`.

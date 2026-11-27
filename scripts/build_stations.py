"""Genera stations.json: versión ligera de los precios oficiales de las gasolineras.

Fuente: API REST del Ministerio para la Transición Ecológica (12 MB). Se queda solo con lo que
usa la página: [lat, lon, rótulo, municipio, dirección, horario, gasolina 95, gasolina 98, diésel].
"""
import json
import sys
import urllib.request

URL = "https://sedeaplicaciones.minetur.gob.es/ServiciosRESTCarburantes/PreciosCarburantes/EstacionesTerrestres/"
FUELS = ["Precio Gasolina 95 E5", "Precio Gasolina 98 E5", "Precio Gasoleo A"]


def num(v, nd=3):
    try:
        return round(float(str(v).replace(",", ".")), nd)
    except ValueError:
        return None


def main(out="stations.json", source=None):
    if source:  # para pruebas: un JSON ya descargado de la API
        with open(source, encoding="utf-8-sig") as f:
            data = json.load(f)
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": "calcular-gasolina (GitHub Actions)"})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = json.loads(r.read().decode("utf-8-sig"))
    rows = []
    for e in data["ListaEESSPrecio"]:
        lat, lon = num(e.get("Latitud"), 5), num(e.get("Longitud (WGS84)"), 5)
        prices = [num(e.get(f)) for f in FUELS]
        if lat is None or lon is None or not any(prices):
            continue
        rows.append([lat, lon, (e.get("Rótulo") or "").strip(), e.get("Municipio"),
                     e.get("Dirección"), e.get("Horario")] + prices)
    if len(rows) < 5000:
        sys.exit(f"Solo {len(rows)} gasolineras: algo raro, no se publica")
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"date": data["Fecha"], "s": rows}, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(rows)} gasolineras, fecha {data['Fecha']}")


if __name__ == "__main__":
    main(*sys.argv[1:])

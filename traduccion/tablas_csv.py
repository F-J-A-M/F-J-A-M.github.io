#!/usr/bin/env python3
"""Escribe los dos CSV fijos de la base de datos de antibacterianos.

    python3 traduccion/tablas_csv.py            los escribe
    python3 traduccion/tablas_csv.py --revisar  comprueba que están al día

Los datos viven dentro de la página, en el bloque <script id="datos">. Esto
los saca y escribe los mismos archivos que descarga el botón de la página:
punto y coma y coma decimal en español, coma y punto decimal en inglés.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PAGINAS = [
    ("antibacterianos/index.html", ";", ",",
     ["Planta", "Parte usada", "Preparacion", "Bacteria", "Cepa", "Gram", "Valor", "Operador", "Unidad", "Medida", "Nota", "Referencia", "DOI de la referencia", "Recopilado de"],
     ["Producto", "Lo produce", "Tipo", "Espectro", "Mecanismo", "Diana", "Uso", "Referencia", "DOI de la referencia", "Recopilado de"],
     "actividad-antibacteriana.csv", "productos-naturales.csv"),
    ("antibacterianos/en/index.html", ",", ".",
     ["Plant", "Part used", "Preparation", "Bacterium", "Strain", "Gram", "Value", "Operator", "Unit", "Measurement", "Note", "Reference", "DOI of the reference", "Compiled from"],
     ["Product", "Produced by", "Type", "Spectrum", "Mechanism", "Target", "Use", "Reference", "DOI of the reference", "Compiled from"],
     "antibacterial-activity.csv", "natural-products.csv"),
]


def ref_txt(r):
    s = ", ".join(p for p in (r.get("autor") and r["autor"] + " et al.", r.get("anio")) if p)
    if r.get("titulo"):
        s += (". " if s else "") + r["titulo"]
    if r.get("revista"):
        s += ". " + r["revista"]
    return s


def csv(sep, cab, filas):
    comilla = lambda v: '"' + v.replace('"', '""') + '"' if re.search(f'["{sep}\n]', v) else v
    return "\r\n".join(sep.join(comilla(str(v)) for v in f) for f in [cab] + filas) + "\r\n"


def main():
    revisar, fallo = "--revisar" in sys.argv, False
    for pagina, sep, dec, cab1, cab2, n1, n2 in PAGINAS:
        ruta = RAIZ / pagina
        html = ruta.read_text(encoding="utf-8")
        datos = re.search(r'id="datos"[^>]*>(.*?)</script>', html, re.S)
        if not datos:
            sys.exit(f"{pagina}: no encuentro el bloque <script id=\"datos\">")
        D = json.loads(datos[1])
        R = D["refs"]
        cita = lambda ids: " | ".join(ref_txt(R[i]) for i in ids)
        dois = lambda ids: " | ".join(R[i]["doi"] for i in ids if R[i].get("doi"))
        valor = lambda v: "" if v is None else str(v).replace(".", dec)
        act = [[a["org"], a["parte"], a["prep"], a["bac"], a["cepa"], a["gram"], valor(a["val"]), a["op"], a["u"],
                a["medida"], a["nota"], cita(a["r"]), dois(a["r"]), a["comp"]] for a in D["act"]]
        np = [[p["prod"], p["org"], p["tipo"], p["esp"], p["mec"], p["diana"], p["uso"],
               cita(p["r"]), dois(p["r"]), p["comp"]] for p in D["np"]]
        for nombre, cab, filas in ((n1, cab1, act), (n2, cab2, np)):
            destino = ruta.parent / nombre
            texto = "\ufeff" + csv(sep, cab, filas)
            if revisar:
                igual = destino.exists() and destino.read_bytes() == texto.encode("utf-8")
                fallo |= not igual
                print(f"{destino.relative_to(RAIZ)}: {'al día' if igual else 'hay que regenerarlo'}")
            else:
                destino.write_text(texto, encoding="utf-8", newline="")
                print(f"{destino.relative_to(RAIZ)}: {len(filas)} filas")
    sys.exit(1 if fallo else 0)


if __name__ == "__main__":
    main()

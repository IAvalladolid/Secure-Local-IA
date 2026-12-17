#!/usr/bin/env python3
import csv, re
from pathlib import Path

IN  = Path.home() / "indice_libros_v7.csv"
OUT = Path.home() / "indice_libros_v8.csv"

RUIDO_EXTRA = [
    r"coldplay", r"mp3", r"info tbs", r"320kbps", r"mylo xyloto",
    r"discograf", r"album", r"tbs/", r"www\.black-sam"
]

def es_ruido_extra(nombre, ruta):
    t = (nombre + " " + ruta).lower()
    return any(re.search(p, t) for p in RUIDO_EXTRA)

with open(IN, newline="", encoding="utf-8") as f:
    filas = list(csv.DictReader(f))

campos = list(filas[0].keys())
for x in filas:
    if x["tipo_archivo"] == "Libro" and es_ruido_extra(x["archivo"], x["ruta"]):
        x["tipo_archivo"] = "Auxiliar"
    # Normalizar resumen vacío
    if x.get("resumen","").strip() in ("", "—"):
        x["resumen"] = "sin_texto"
        x["tiene_texto"] = "no"
    elif x.get("resumen","").strip() and x.get("resumen") != "sin_texto":
        x["tiene_texto"] = "sí"

with open(OUT, "w", newline="", encoding="utf-8") as out:
    wr = csv.DictWriter(out, fieldnames=campos); wr.writeheader(); wr.writerows(filas)

print("Generado:", OUT)

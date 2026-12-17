#!/usr/bin/env python3
import csv, re
from pathlib import Path

IN  = Path.home() / "indice_libros_v6.csv"
OUT = Path.home() / "indice_libros_v7.csv"

RUIdo = [
    r"tracklist", r"^leeme", r"^readme", r"foo_", r"hotdrop", r"lfm",
    r"version big-fi", r"dancehall", r"^by mike", r"torrent", r"links",
    r"regalos", r"nuevo documento", r"demonoid", r"ahashare", r"^read\.me",
    r"^info\.txt$", r"^comments\.txt$", r"^dir\.txt$"
]
TECNICO_HINT = [
    r"manual", r"gu[ií]a", r"recetario", r"construcci[oó]n", r"bricolaje",
    r"carpinter", r"harman", r"kardon", r"kia", r"ford", r"lavadora", r"avr",
    r"motor", r"diesel", r"permacultura", r"agricultura", r"psicomagia",
    r"anatom[ií]a", r"yoga", r"meditaci[oó]n", r"psicoan[aá]lisis"
]

def es_ruido(nombre, ruta):
    t = (nombre + " " + ruta).lower()
    return any(re.search(p, t) for p in RUIdo)

def es_tecnico_por_nombre(nombre):
    n = nombre.lower()
    return any(re.search(p, n) for p in TECNICO_HINT)

with open(IN, newline="", encoding="utf-8") as f:
    filas = list(csv.DictReader(f))

campos = list(filas[0].keys())
if "tiene_texto" not in campos: campos.append("tiene_texto")

for x in filas:
    res = (x.get("resumen") or "").strip()
    x["tiene_texto"] = "no" if res in ("", "sin_texto") else "sí"
    if x["tipo_archivo"] == "Libro":
        if es_ruido(x["archivo"], x["ruta"]):
            x["tipo_archivo"] = "Auxiliar"
        elif x["categoria"] == "Documento" and es_tecnico_por_nombre(x["archivo"]):
            x["categoria"] = "Técnico"

with open(OUT, "w", newline="", encoding="utf-8") as out:
    wr = csv.DictWriter(out, fieldnames=campos); wr.writeheader(); wr.writerows(filas)

print("Generado:", OUT)

#!/usr/bin/env python3
import csv, collections
from pathlib import Path

RUTA = Path.home() / "indice_libros_v8.csv"
SALIDA = Path.home() / "indice_libros.md"

with open(RUTA, newline="", encoding="utf-8") as f:
    filas = [x for x in csv.DictReader(f) if x["tipo_archivo"]=="Libro"]

por_cat = collections.defaultdict(list)
for x in filas:
    por_cat[x["categoria"]].append(x)

orden = ["Novela","Ensayo","Teatro","Poesía","Biografía","Historia","Ciencia","Técnico","Documento","Otro"]
with open(SALIDA, "w", encoding="utf-8") as out:
    out.write("# Índice de libros\n\n")
    out.write(f"Total libros: {len(filas)}\n\n")
    for cat in orden:
        if cat not in por_cat: continue
        out.write(f"\n## {cat} ({len(por_cat[cat])})\n\n")
        for x in sorted(por_cat[cat], key=lambda z: z["archivo"].lower()):
            titulo = x.get("titulo") or Path(x["archivo"]).stem
            autor = x.get("autor") or "—"
            tema = x.get("tema") or "—"
            resumen = x.get("resumen") or "—"
            out.write(f"- **{titulo}** — *{autor}*  \n")
            out.write(f"  Tema: {tema}  \n")
            out.write(f"  Resumen: {resumen}  \n")
            out.write(f"  Archivo: `{x['ruta']}`\n\n")
print("Generado:", SALIDA)

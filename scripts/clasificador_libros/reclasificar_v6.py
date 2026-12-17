#!/usr/bin/env python3
import csv, json, subprocess, shutil, requests
from pathlib import Path

IN  = Path.home() / "indice_libros_v5.csv"
OUT = Path.home() / "indice_libros_v6.csv"
OLLAMA = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:1.5b"
DUDOSAS = {"Documento", "Otro"}

def extraer(ruta, maxc=2500):
    p = Path(ruta); ext = p.suffix.lower()
    try:
        if ext == ".txt":
            return p.read_text(encoding="utf-8", errors="ignore")[:maxc]
        if ext == ".pdf":
            # 1) pypdf
            try:
                from pypdf import PdfReader
                rd = PdfReader(str(p)); t = ""
                for pg in rd.pages[:4]:
                    t += pg.extract_text() or ""
                    if len(t) >= maxc: break
                if t.strip(): return t[:maxc]
            except Exception:
                pass
            # 2) pdftotext (poppler-utils) si existe
            if shutil.which("pdftotext"):
                try:
                    out = subprocess.run(["pdftotext","-l","4","-q",str(p),"-"],
                                         capture_output=True, text=True, timeout=20)
                    return (out.stdout or "")[:maxc]
                except Exception:
                    pass
        if ext == ".epub":
            import ebooklib
            from ebooklib import epub
            from bs4 import BeautifulSoup
            bk = epub.read_epub(str(p)); t = ""
            for it in bk.get_items_of_type(ebooklib.ITEM_DOCUMENT):
                t += BeautifulSoup(it.get_content(), "html.parser").get_text()
                if len(t) >= maxc: break
            return t[:maxc]
    except Exception:
        return ""
    return ""

def pedir_ia(nombre, carpeta, fragmento):
    prompt = f"""Eres bibliotecario. Clasifica este archivo.
Nombre: {nombre}
Carpeta: {carpeta}
Fragmento: {fragmento[:2000] if fragmento else "(sin texto)"}

Responde SOLO JSON válido. Usa exactamente estas claves y valores permitidos:
{{
  "es_libro": "si" o "no",
  "categoria": una de: Novela, Ensayo, Teatro, Poesía, Técnico, Ciencia, Historia, Biografía, Documento, Otro,
  "tema": una frase breve (máx 10 palabras),
  "resumen": una sola frase (máx 25 palabras) o "sin_texto",
  "confianza": "alta", "media" o "baja"
}}
No copies las palabras "frase breve" ni "una sola frase"; escribe el contenido real.
"""
    payload = {"model":MODELO,"prompt":prompt,"stream":False,
               "format":"json","options":{"temperature":0.1}}
    r = requests.post(OLLAMA, json=payload, timeout=120)
    r.raise_for_status()
    return json.loads(r.json().get("response","{}"))

with open(IN, newline="", encoding="utf-8") as f:
    filas = list(csv.DictReader(f))
campos = list(filas[0].keys())
if "resumen" not in campos: campos.append("resumen")

dudosos = [x for x in filas if x["tipo_archivo"]=="Libro" and (x["categoria"] in DUDOSAS or x.get("confianza") in ("media","baja"))]
print(f"Total: {len(filas)} | Dudosos reales: {len(dudosos)}")

for i, fila in enumerate(dudosos, 1):
    frag = extraer(fila["ruta"])
    try:
        d = pedir_ia(fila["archivo"], Path(fila["ruta"]).parent.name, frag)
    except Exception as e:
        print(f"[{i}] ERROR {fila['archivo']}: {e}")
        continue
    cat = d.get("categoria","Otro")
    if cat not in {"Novela","Ensayo","Teatro","Poesía","Técnico","Ciencia","Historia","Biografía","Documento","Otro"}:
        cat = "Otro"
    fila["categoria"] = cat
    fila["tema"] = d.get("tema","")
    fila["resumen"] = d.get("resumen","sin_texto")
    fila["confianza"] = d.get("confianza","baja")
    if i % 10 == 0 or i == len(dudosos):
        print(f"[{i}/{len(dudosos)}] {fila['archivo']} -> {cat}")
        # guardado incremental
        with open(OUT, "w", newline="", encoding="utf-8") as out:
            wr = csv.DictWriter(out, fieldnames=campos); wr.writeheader(); wr.writerows(filas)

print("Guardado final:", OUT)

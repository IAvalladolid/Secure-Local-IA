# 📚 Clasificador de Libros con IA Local

Pipeline para clasificar y resumir documentos usando Qwen 2.5 1.5B vía Ollama.

## 📋 Requisitos

- Ollama con el modelo `qwen2.5:1.5b`:
  ```bash
  ollama pull qwen2.5:1.5b

    Python 3 con pypdf, ebooklib, beautifulsoup4, requests:
    bash

    pip install --user pypdf ebooklib beautifulsoup4 requests

    Disco de documentos montado en solo lectura (ro,noexec,nosuid).

    Opcional: poppler-utils para mejor extracción de PDFs antiguos:
    bash

    sudo dnf install -y poppler-utils

🚀 Orden de Ejecución
Paso	Script	Salida
1	reclasificar_v6.py	indice_libros_v6.csv
2	postproceso_v7.py	indice_libros_v7.csv
3	postproceso_v8.py	indice_libros_v8.csv
4	generar_markdown.py	indice_libros.md
🛡️ Seguridad

    Disco montado con ro,noexec,nosuid.

    Escritura solo en ~/.

    Sin llamadas externas.

    Guardado incremental en reclasificar_v6.py.

📊 Ejemplo de Salida
markdown

# Índice de libros

Total libros: 387

## Novela (65)

- **Bodas - Albert Camus** — *Albert Camus*  
  Tema: Historia  
  Resumen: sin_texto  
  Archivo: `/home/poopens/libros_data/.../Bodas - Albert Camus.pdf`

🧑‍🏫 Notas Didácticas

    Heurísticas antes que IA: filtros por nombre/extensión ahorran tiempo.

    sin_texto no es error: indica PDF escaneado o sin capa de texto.

    Versionado de CSV permite comparar y volver atrás.

📄 Licencia

Parte de Secure-Local-IA. Licencia MIT.

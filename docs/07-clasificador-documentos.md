# 📚 Módulo 07 — Clasificador de Documentos con IA Local

## 📖 Descripción

Pipeline para analizar, clasificar y resumir grandes colecciones de documentos locales (libros, manuales, PDFs, EPUBs, TXT) usando el motor de IA local (Ollama + Qwen 2.5).

El objetivo es convertir una carpeta desordenada de cientos o miles de archivos en un índice navegable y seguro, sin enviar datos a la nube y sin riesgo de modificar los originales.

## 🛡️ Principios de Seguridad

| Principio | Implementación |
| :--- | :--- |
| Solo lectura | El disco se monta con `ro,noexec,nosuid`. |
| Aislamiento de red | Ollama escucha solo en la red interna de contenedores y firewalld restringe el acceso. |
| Escritura controlada | Los scripts escriben solo en `~/`. |
| Versionado | Cada fase genera un CSV nuevo (`v6`, `v7`, `v8`). |

## 🧠 Arquitectura

```text
Carpeta de origen (ro)
        │
        ▼
reclasificar_v6.py ──► indice_libros_v6.csv
        │
        ▼
postproceso_v7.py ──► indice_libros_v7.csv
        │
        ▼
postproceso_v8.py ──► indice_libros_v8.csv
        │
        ▼
generar_markdown.py ──► indice_libros.md

🛠️ Montaje Seguro del Disco

mkdir -p ~/libros_data
sudo mount -t ntfs-3g -o ro,noexec,nosuid,uid=$(id -u),gid=$(id -g) /dev/sdX1 ~/libros_data

Verificación:


mount | grep sdX1

Debe mostrar ro,noexec,nosuid.

Prueba de blindaje (debe fallar):

touch ~/libros_data/prueba.txt

🔥 Firewall (Ollama + Contenedores)

Si Ollama debe ser accesible desde un contenedor:

sudo systemctl edit ollama.service

Añadir:
ini

[Service]
Environment="OLLAMA_HOST=0.0.0.0:xxxxx"

Recargar:


sudo systemctl daemon-reload
sudo systemctl restart ollama

Restringir con firewalld a la red de contenedores (adaptar la interfaz a tu entorno): 


sudo firewall-cmd --permanent --zone=trusted --add-interface=docker0
sudo firewall-cmd --reload


🚀 Orden de Ejecución

    Montar el disco en ro.

    Verificar Ollama: ollama list.

    Ejecutar reclasificar_v6.py.

    Ejecutar postproceso_v7.py y postproceso_v8.py.

    Ejecutar generar_markdown.py.

Resultado: ~/indice_libros.md.

📊 Métricas
Métrica	Significado
Categorías	Distribución por género.
Confianza	Certeza del modelo (alta/media/baja).
tiene_texto	Si el archivo tenía texto extraíble.

🧑‍🏫 Lecciones Aprendidas

    Las heurísticas antes que la IA ahorran tiempo y mejoran la calidad.

    La IA local no es magia: Qwen 1.5B tiende a Documento/Otro cuando no hay texto.

    Los PDFs escaneados no se pueden resumir sin OCR.

    El versionado de CSV permite iterar sin miedo.

📄 Licencia

Parte de Secure-Local-IA. Licencia MIT.

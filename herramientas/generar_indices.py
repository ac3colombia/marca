#!/usr/bin/env python3
"""Genera un index.html en cada carpeta de archivos de marca, para que
GitHub Pages muestre la lista de archivos (Pages no lista carpetas).
Uso: python3 herramientas/generar_indices.py  (desde la raíz del repo)"""
import html, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARPETAS = ["logos", "favicon", "iconos", "colores", "plantillas", "mockups"]
NOMBRES = {
    "logos": "Logos", "favicon": "Favicon", "iconos": "Íconos", "colores": "Colores",
    "plantillas": "Plantillas", "mockups": "Mockups", "svg": "SVG (vector, web)",
    "pdf": "PDF (vector, imprenta)", "png": "PNG (fondo transparente)",
    "png-vista-previa": "PNG de vista previa (con fondo)", "png-pequenos": "PNG pequeños",
}
IMAGENES = (".png", ".jpg", ".jpeg", ".svg")
CSS = """body{margin:0;font-family:Poppins,system-ui,sans-serif;color:#000B45;background:#fff}
header{background:#001487;color:#fff;padding:20px 24px;border-bottom:4px solid #FF6B5D}
header a{color:#fff}main{max-width:1100px;margin:0 auto;padding:24px}
h1{margin:0;font-size:1.5rem}nav{font-size:.9rem;margin-top:6px}
ul.sub{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:12px}
ul.sub a{display:block;padding:10px 16px;border:1px solid #D9DDEB;border-radius:10px;text-decoration:none;color:#001487}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:14px}
.card{border:1px solid #D9DDEB;border-radius:12px;padding:12px;text-align:center;font-size:.8rem;word-break:break-all}
.card .img{height:120px;display:flex;align-items:center;justify-content:center;
background:repeating-conic-gradient(#EEF1FA 0 25%,#fff 0 50%) 0/16px 16px;border-radius:8px;margin-bottom:8px}
.card img{max-width:100%;max-height:110px}.card a{color:#001487}
.oscuro .img{background:#001487}p.nota{color:#636B8F}"""

def tamano(ruta):
    b = os.path.getsize(ruta)
    return f"{b/1024:.0f} KB" if b < 1024*1024 else f"{b/1024/1024:.1f} MB"

def pagina(rel):
    abs_ = os.path.join(RAIZ, rel)
    partes = rel.split("/")
    titulo = NOMBRES.get(partes[-1], partes[-1])
    migas = ['<a href="' + "../" * len(partes) + '">Guía de marca</a>']
    for i, p in enumerate(partes[:-1]):
        migas.append(f'<a href="{"../" * (len(partes) - 1 - i)}">{html.escape(NOMBRES.get(p, p))}</a>')
    subdirs = sorted(d for d in os.listdir(abs_) if os.path.isdir(os.path.join(abs_, d)))
    archivos = sorted(f for f in os.listdir(abs_) if os.path.isfile(os.path.join(abs_, f)) and f != "index.html")
    cuerpo = []
    if subdirs:
        cuerpo.append('<ul class="sub">' + "".join(
            f'<li><a href="{html.escape(d)}/">{html.escape(NOMBRES.get(d, d))}</a></li>' for d in subdirs) + "</ul>")
    if archivos:
        tarjetas = []
        for f in archivos:
            ruta = os.path.join(abs_, f)
            oscuro = any(k in f for k in ("blanco", "negativo"))
            vista = (f'<img src="{html.escape(f)}" alt="" loading="lazy">' if f.lower().endswith(IMAGENES)
                     else f'<span>{html.escape(f.rsplit(".", 1)[-1].upper())}</span>')
            tarjetas.append(f'<div class="card{" oscuro" if oscuro else ""}"><div class="img">{vista}</div>'
                            f'<a href="{html.escape(f)}" download>{html.escape(f)}</a><br>{tamano(ruta)}</div>')
        cuerpo.append('<div class="grid">' + "".join(tarjetas) + "</div>")
    doc = f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titulo)} · Marca AC3</title><style>{CSS}</style></head><body>
<header><h1>{html.escape(titulo)}</h1><nav>{" › ".join(migas)}</nav></header>
<main><p class="nota">Haz clic en un archivo para descargarlo. Reglas de uso en la
<a href="{"../" * len(partes)}">guía de marca</a>.</p>{"".join(cuerpo)}</main></body></html>
"""
    with open(os.path.join(abs_, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(doc)

for c in CARPETAS:
    for dirpath, dirnames, _ in os.walk(os.path.join(RAIZ, c)):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        pagina(os.path.relpath(dirpath, RAIZ).replace(os.sep, "/"))
print("Índices generados.")

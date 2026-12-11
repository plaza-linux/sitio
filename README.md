# plazalinux.org

Sitio y bitácora de Plaza Linux, generado con [Pelican](https://getpelican.com/), el mismo motor que usa el blog de Debian.

## Escribir una entrada

Crear un archivo Markdown en `content/` con este encabezado:

```
Title: Título de la entrada
Date: 2026-12-09 21:00
Slug: titulo-de-la-entrada
Category: Bitácora
Summary: Una línea que resume la entrada.
```

Las páginas fijas van en `content/pages/`.

## Probar en local

```
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
pelican content -l -r
```

Abrir http://localhost:8000

## Publicación

Cloudflare Pages publica cada cambio que entra a la rama principal.

| Campo | Valor |
|---|---|
| Framework preset | None |
| Build command | `pelican content -s publishconf.py` |
| Build output directory | `output` |
| Variable de entorno | `PYTHON_VERSION` = `3.12` |

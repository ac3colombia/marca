# Marca de AC3

Archivos oficiales de la identidad de la **Asociación de Cartografía Colaborativa de Colombia (AC3)**, capítulo de OpenStreetMap en Colombia.

**Guía de marca (reglas de uso):** https://ac3colombia.github.io/marca/

**Descargas:** cada carpeta tiene su página con vista previa, por ejemplo https://ac3colombia.github.io/marca/logos/ o https://ac3colombia.github.io/marca/iconos/

![Logo de AC3](logos/png/AC3_logo-horizontal-descriptor_color.png)

## Qué hay aquí

| Carpeta | Qué contiene | Para qué |
|---|---|---|
| `logos/svg` | Todas las versiones del logo en vector | Web, Canva, Figma, Inkscape (recomendado) |
| `logos/pdf` | Las mismas versiones en PDF vectorial | Imprenta, pendones, gran formato |
| `logos/png` | PNG con fondo transparente (3000 px; símbolo 1200 px) | Documentos y apps que no aceptan SVG |
| `logos/png-vista-previa` | Versiones blancas y negativas con fondo | Solo para ver cómo se ven |
| `logos/png-pequenos` | Logo de 180×60 px y símbolo | Firmas de correo, avatares pequeños |
| `favicon` | Símbolo simplificado de 16, 32, 48, 180 y 512 px | Ícono de páginas web y apps |
| `iconos` | 12 íconos de la marca, en azul y en blanco, en SVG y PNG de 512 px | Posts, presentaciones, web |
| `colores` | Paleta en CSS y JSON | Páginas web y aplicaciones |
| `plantillas` | Plantilla de documento | Cartas e informes |
| `mockups` | Ejemplos de aplicación (tarjeta, escarapela, pendón, camiseta, presentación, web, celular) | Referencia |

### Versiones del logo

- **Horizontal con descriptor:** la principal.
- **Horizontal:** sin descriptor, para espacios bajos.
- **Vertical:** pendones, escarapelas y formatos verticales.
- **Símbolo** y **símbolo simplificado:** el simplificado es para tamaños menores de 32 px.

Cada una viene en:
- `color` (azul y coral) para fondos claros;
- `negativo` (blanco y coral) para fondos azules u oscuros;
- `mono-azul`, `mono-negro` y `mono-blanco`, a una sola tinta.

## Reglas rápidas

1. Usa los archivos tal como están: no deformes, no rotes, no cambies colores ni agregues efectos.
2. Respeta el área de protección. Ya viene incluida en los archivos.
3. Fondos claros: versión `color`. Fondos azules o fotos: versión `negativo`.
4. Un solo acento coral por pieza.
5. Tipografía: **Poppins**, gratuita, en [Google Fonts](https://fonts.google.com/specimen/Poppins).
6. Si usas el mapa como fondo, incluye «© Colaboradores de OpenStreetMap».

### Colores

| Color | Hex | Uso |
|---|---|---|
| Azul AC3 | `#001487` | Principal |
| Coral | `#FF6B5D` | Acento |
| Azul noche | `#000B45` | Fondos oscuros y texto |
| Niebla | `#EEF1FA` | Fondos claros |
| Gris | `#636B8F` | Texto secundario |

### Íconos en publicaciones

![Íconos](iconos/vista_previa.png)

- **Uno por idea.** Por ejemplo, uno en cada lámina de un carrusel, o como viñetas en una lista corta.
- **Sin modificarlos:** solo contorno, sin relleno, sombras ni degradados, y un solo punto coral.
- **Todos del mismo tamaño** en una pieza. Están diseñados en una retícula de 24 px y se escalan en múltiplos (48, 72, 96…).
- **Fondo:** la versión `azul` va sobre blanco o niebla; la versión `blanco` va sobre azul AC3.

## Mantenimiento

Si agregas o cambias archivos, regenera las páginas de las carpetas antes del commit:

```
python3 herramientas/generar_indices.py
```

## Uso de la marca

El logo y la identidad son de AC3. Pueden usarse para referirse a AC3 y en piezas de AC3 o de sus aliados con autorización. No pueden usarse para dar a entender un respaldo que no existe. Preguntas: contacto@ac3.org.co.

Diseño de identidad: Manuel Martínez.

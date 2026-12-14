# Contexto del proyecto: Website Proposals (SEOLVIT)

Lee este archivo completo antes de hacer nada.

## Objetivo
Crear propuestas de rediseño web (moderno, estilo 2026, con animaciones sutiles, no recargadas) para clientes de SEOLVIT, a partir del sitio actual de cada uno (textos, logo, fotos). Después una compañera las ofrece al cliente. Idioma con la usuaria: español.

## Fuente de datos
Hoja de Google "PROPOSAL WEBSITES | SEOLVIT" (pestaña "Leads de websites"):
(el enlace no se guarda aquí; la usuaria lo entrega en cada sesión)
**REGLA: NO modificar ni subir nada a esa hoja sin autorización explícita de la usuaria. Solo leer.**

## Alcance: SOLO los clientes de Dani (columna "Responsable")
Los de Arnaldo NO se hacen. Nolascos Home Improvement ya está completado por otra vía.

| Cliente | Sitio actual | Estado |
|---|---|---|
| Velasquez Masonry and Construction | velasquezmasonryconstruction.com | LISTO (`velasquez-masonry/`) |
| Chavez Construction Corp | chavezconstructioncorp.com | LISTO (`chavez-construction/`) |
| Cabral Carpentry and Tiling | cabraljr04.wixsite.com/cabralcarpentrytile | LISTO (`cabral-carpentry/`) |
| Acevedos Masonry (Lowell) | acevedosmasonryco.com | PENDIENTE, el sitio no carga desde el entorno |
| Quinonez Landscaping (Worcester) | quinonezllc.com | PENDIENTE, no carga |
| Eduardo's Construction & Paving (Lynn) | eduardosconstructionandpaving.com | HECHO (ronda 5) |
| Ramirez Masonry (Lynn) | ramirezmasonrypro.com | PENDIENTE, 502 |
| Marin Home Pro (Framingham) | marinhomepro.com | PENDIENTE, Cloudflare 403 |
| Castro's Construction Masonry (Lowell) | castrosgeneralconstructioninc.com | PENDIENTE, "Website not found" |
| Solis Brothers Masonry & Landscaping (Saugus) | solisbrothersmasonrylandscapinginc.com | LISTO, lote 1 (`solis-brothers-masonry/`). Fotos de servicio completas (hero walkway con foto de personas) |
| Alcantara Hardwood Floors (Lowell) | alcantarahardwood.com | LISTO, lote 1 (`alcantara-hardwood-floors/`). Fotos de servicio completas |
| Linares Electric (Framingham) | ihiredlinares.com | LISTO, lote 1 (`linares-electric/`). Sin fotos propias: fotos de servicio completas; telefono del sitio (508) 290-5045 vs hoja (508) 466-5528, confirmar |
| J. Reyes Landscaping (Methuen) | jreyeslandscaping | LISTO, lote 2 (`jreyes-landscaping/`). Sin logo (wordmark), sin email; ciudad sitio Methuen vs hoja Lawrence. Fotos de servicio completas |
| Aroldos Painting (Lynn) | aroldos painting | LISTO, lote 2 (`aroldos-painting/`). Fotos de servicio completas; areas inferidas |
| Legacy Stoneworks (Framingham) | legacy stoneworks | LISTO, lote 2 (`legacy-stoneworks/`). direccion y areas inferidas |

Los datos de contacto y redes de cada uno están en la hoja (pedir el enlace a la usuaria).

## Estructura del repositorio (un solo repo, una carpeta por empresa)
- `index.html`: portada con tarjetas. Las "Listo" tienen botones **Antes** (sitio anterior) y **Después** (nueva propuesta).
- Cada empresa es un **sitio multipágina** con la MISMA estructura: `index.html` (Home), `about-us/`, `projects/`, `contact-us/` y `services/<servicio>/` (una página por servicio). El menú es Home, About Us, Services (desplegable con `#`, sin página propia), Projects, Contact Us.
- SEO por página: title y meta description únicos, un solo H1 con servicio + localidad, jerarquía H2/H3, breadcrumbs, alt en imágenes, JSON-LD (LocalBusiness, Service, FAQPage). `NOINDEX = True` en `_build/build.py` (propuestas no indexables; ponerlo en False al publicar de verdad).
- **Cada web tiene identidad propia, basada en su logo**: Velasquez = ladrillo/carbón, tipografía ancha y cortes diagonales; Chavez = turquesa sobre negro, techo/blueprint y servicios en filas numeradas; Cabral = taller/póster, bordes duros, amarillo de cinta métrica. El estilo propio vive en `_build/theme_<empresa>.css` y la paleta/fuentes en `data_<empresa>.py`. Nolasco (otro repo) es la referencia de calidad, pero no deben parecerse entre sí.
- Heros de About Us / Projects / Contact Us: si existe `<empresa>/img/hero-about.jpg|png|webp`, `hero-projects.*` o `hero-contact.*`, se usan automáticamente (título centrado sobre el espacio libre). Los prompts para generarlas están en `PROMPTS-IMAGENES.md`. Se crean fuera y la usuaria las pasa por el chat.
- **Todo se genera** con `python3 _build/build.py` desde `_build/`: `site.css`/`site.js` (estructura común), `data_<empresa>.py` (contenido, paleta, fuentes, servicios, fotos). NO editar a mano los HTML generados: cambiar los datos y volver a ejecutar.
- Cada página lleva una cinta "concept preview by SEOLVIT" con enlace "View previous website" y el formulario aún no envía nada.
- Rama de trabajo de la última sesión: `claude/stoic-goodall-nsqbc7` (la anterior fue `claude/laughing-pascal-3bl0wj`). No crear PR salvo que la usuaria lo pida.

## Publicación
La usuaria quiere URLs tipo `website-proposal` + nombre de la empresa. GitHub Pages **no** se puede activar desde el entorno (el proxy bloquea la API). La usuaria debe activarlo a mano: Settings → Pages → Deploy from a branch → rama `claude/laughing-pascal-3bl0wj` → `/ (root)`. URL esperada: `https://techteamseolvit-cell.github.io/website-proposal/<carpeta>/`.

## Estándares aplicados (skills usadas)
Skills de diseño, movimiento, CSS animations y tipografía: transiciones con propiedades explícitas (nunca `transition: all`), reveal con 12px + blur 4px escalonado ~100ms, `prefers-reduced-motion`, `text-wrap: balance/pretty`, números tabulares, contraste AA, texto de cuerpo ≥ 1rem, botones con `scale(.96)` al presionar.

## Acceso de red del entorno "Default"
Dominios permitidos: los 9 de arriba, `www.` de Velasquez y Chavez, `cdn.hibuwebsites.com`, `le-cdn.hibuwebsites.com`, `static.wixstatic.com`.
Los conectores MCP (AnimatedWebs, 8B, CellCog, Canva, Figma, etc.) fallaron con 403 por la red. Solución acordada: en Edit del entorno poner Network access en Full y abrir sesión nueva; autorizar conectores en https://claude.ai/customize/connectors. **Si una herramienta falla o falta, avisar siempre a la usuaria con el motivo y el paso para arreglarlo.**

## Regla de redacción
No usar rayas largas (—) ni medias (–) en ningún texto de las páginas (revelan que fue hecho con IA). Usar comas, puntos o dos puntos. Revisar con `grep -c "—"` antes de subir.

## Pendiente
1. Hacer las 6 propuestas restantes. Intentar primero leer cada sitio (con acceso completo de red). Si no carga, la usuaria pasará el HTML (Ctrl+U) y las fotos/logo; si no, usar los datos de la hoja con imágenes de relleno marcadas.
2. Cuando existan, actualizar las tarjetas "Pendiente" del `index.html` raíz a "Listo" con su enlace.
3. Pedir a la usuaria que active GitHub Pages (o preparar un flujo de GitHub Actions si lo prefiere).
4. Verificar cada página en escritorio y celular antes de subir.
5. Los servicios de Cabral fueron deducidos de sus fotos; la usuaria debe confirmarlos.
6. Las localidades/áreas de servicio de Chavez (Malden, Medford, Chelsea, Revere, Somerville, Boston) y Cabral (Attleboro, Mansfield, Taunton, Easton, Foxborough) son supuestas: contrastar con la hoja y las keywords locales del documento de Google.
7. Varias páginas de servicio reutilizan fotos de otros servicios (Velasquez solo tiene 4 fotos; Chavez no tiene foto de cocina): pedir fotos específicas.

## Ronda 3 (nuevos sitios)
- Construidos: quinonez-landscaping (verde/crema, collage redondeado), marin-home-pro (teal/naranja/amarillo del logo, hero con techo), acevedos-masonry (piedra/cobre, sin logo: wordmark de texto). Datos en `_build/data_{quinonez,marin,acevedos}.py`, temas `theme_*.css`.
- Pendiente: hero-about/projects/contact (9 imágenes generadas por el usuario; poner en `<empresa>/img/hero-*.webp`), Eduardo (solo 3 fotos, sin logo; fotos ya en eduardos-construction/img), Ramirez y Castro (solo enlaces de Google: pedir logo + fotos).
- `place` en data = texto de zona ("MetroWest") cuando la oficina está en otra ciudad.
- Por confirmar: teléfono Marin (508-816-2178 vs 929-242-6868), pueblos de servicio de Marin/Acevedos, dirección Acevedos.

## Ronda 4 (variación de diseño)
- Layout por empresa en `CO["lay"]` (final de cada data_*.py): svc (cards|tiles|bento|zigzag|slider|rows), gal (masonry|grid|feature|strip), proc (steps|line|big), stats (dark|accent|light), cta (box|full|photo|stripe), mob (bar|fab|pill), bg (sv/ab/st/pj/pr/ar → "", alt, dark, tint), about_rev, cta_img. Hero: bg | split | collage | arch | angle.
- Heroes About/Projects/Contact: texto a la izquierda, imagen anclada a la derecha (zoom 122%), scrim de marca a la izquierda; el tono del texto sale de `_tone()` (zona izquierda-centro).
- Fuentes: Velasquez Big Shoulders Display + Inter Tight; Chavez Sora + Manrope; Cabral Anton + Barlow; Quinonez Fraunces + DM Sans; Marin Bricolage Grotesque + Nunito Sans; Acevedo's Red Hat Display/Text (rojo original #d41212, negro, blanco).
- Prompts nuevos (Eduardo, Ramirez, Castro): materiales en el lado DERECHO, dispersos y naturales, centro/izquierda vacío.
- AnimatedWebs necesita re-autenticación (/mcp) para inspiración.


## Ronda 5 (Eduardo's, Ramirez, Castro's) y auditorías
- 3 webs nuevas: `eduardos-construction` (negro/gris + naranja #FF5B14, Fjalla One + Source Sans 3, sin logo, wordmark de texto), `ramirez-masonry` (rojo #C8102E, negro, dorado #F2C200; Alfa Slab One + Yellowtail; CTA con la troca del cliente `cta="truck"`, imágenes `cta-truck.webp` y `cta-truck-m.webp`), `castros-construction` (terracota #C9743F, marrón, crema; Cormorant Garamond + Jost; hero split con máscara de casa del logo).
- Cada una usa `hero-about/projects/contact.webp` (generadas por el usuario) y 3 fondos `bg-*.webp` aplicados en CSS como texturas de sección (ver theme_*.css).
- Las URLs de `--cta-img` / `--cta-img-m` ahora se definen en `assets/site.css` (`:root{--cta-img:url(../img/...)}`); en inline style no resolvían.
- Teléfonos: Ramirez 978-648-1986 (camión + hoja de leads); Castro's 978-608-6741; Eduardo's 781-513-5260. Las webs originales de Ramirez y Castro no cargan; los servicios salen del rotulado del camión y de las fotos. Pendiente confirmar con los clientes.
- Auditorías (scratchpad): layout/padding (`audit.js`) y contraste por muestreo de píxeles (`contrast.js`, WCAG AA 4.5:1 texto normal / 3:1 grande). Falsos positivos conocidos: texto con `background-clip:text` (Chavez em), pegatina rotada (Cabral "Since 2016"), imágenes lazy sin cargar (Ramirez figcaption).

## Ronda 6 (feedback del cliente, aplicado a las 9 webs)
- Ribbon: quitado el enlace "View previous website"; queda el aviso de propuesta/no sitio en vivo. El índice raíz mantiene Antes/Después (uso interno).
- Carruseles (`.g-slider`, `.g-strip`): sin scrollbar; JS añade flechas + puntos (site.js). Tarjetas Quinonez a igual altura.
- Galerías sin tarjeta huérfana: `gal_items()` en build.py (feature = múltiplos de 4, grid = múltiplos de 3 o 4 col `.c4`); botón "See all projects" centrado (`.more-row`).
- Fondos vecinos distintos: `pick_bg`/`faq_bg`/`areas_bg` en build.py; FAQ ≠ proceso ≠ service area; el último bloque antes del footer nunca es dark. Auditoría: scratchpad `adj.js`.
- `.cta-box` ahora con fondo claro y padding arriba/abajo (no choca con sección oscura previa).
- Quinonez: footer con imagen (`footer_img` → `--footer-img`) + degradado verde, sin esquinas redondeadas; strip en verde oscuro (contraste).
- Velasquez: strip bajo el marquee = fondo blanco + tarjetas grises sueltas (sin líneas superiores).
- Datos verificados contra la hoja "PROPOSAL WEBSITES | SEOLVIT": ciudades y teléfonos coinciden en las 9 webs (Marin 508-816-2178 es el correcto).

## Regla de prompts de imágenes (formato aprobado, no preguntar de nuevo)
Enviar SIEMPRE en el chat (nunca en el repo), completos y listos para copiar y pegar; cada prompt independiente, con la paleta en hex dentro del texto, sin "paleta propuesta" suelta fuera del bloque. Por sitio, 6 prompts: 3 heroes + 3 fondos de material (mismo formato que PROMPTS-RONDA-2.md y que la ronda de Ortiz Rodas).
- Heroes (About, Projects, Contact): cenital 90° (flat lay), 16:9, superficie mate oscura con el tono de marca; objetos del oficio SOLO en el lado derecho (~45%), esparcidos y rotados; izquierda y centro vacíos, sin texto.
- Fondos: textura/material a pantalla completa, 16:9, sin objetos ni texto, zona tranquila para texto, un acento fino del color de marca.
- **NUNCA logos en los prompts**: no pedir logo en posavasos, taza ni ningun objeto; no decir "attached logo"; no adjuntar el logo como referencia; no poner el nombre de la empresa como texto en posavasos o taza. Posavasos siempre liso, sin texto. Sin marcas, sin texto legible, sin personas. La taza de café va SOLO en el hero de Contact (sobre posavasos liso sin texto). En About y Projects NO hay taza ni vaso; escribir explícitamente "no coffee mug, no cup" en esos prompts.
- Fotos de servicio faltantes: 2 por servicio (A/B), plantilla /proshot de GUIA-PROPUESTAS-WEB-SEOLVIT.md (luz natural, exterior, clase media, WEBP, nombre exacto svc-<servicio>-a/b.webp); reutilizar las existentes (asphalt-repair, chimney, commercial, driveway-stone, flooring, handyman, painting, patio, snow).
- **NUNCA personas en los prompts de fotos de servicio/proyectos** (imperativo del usuario): ni trabajadores, ni manos, ni brazos, ni siluetas, ni sombras de personas; solo el trabajo terminado o en progreso sin gente. Cada prompt debe decir explicitamente "No people, no workers, no hands, no body parts, no silhouettes or shadows of people."
- Hero de pagina de servicio: si existe `<sitio>/img/hero-svc-<slug>.webp` se usa como hero (puede tener personas, va oscurecida); las fotos limpias sin personas quedan para tarjeta/cuerpo/galeria. Si el servicio no tiene foto limpia, la tarjeta usa el hero.
- Hubs: `index.html` (raiz) = SOLO propuestas de Dani y Arnaldo (18, no tocar). `pendientes/index.html` = propuestas nuevas de la lista pendiente (lote 1 en adelante; hoy 6). Para cada sitio nuevo: agregarlo al final de `cos` en build.py (cos[10:] va a /pendientes/) y poner `index-img/<key>.jpg`.
- CTA final de los sitios pendientes = variante `cta="bleed"` (ancho completo, sin margen): capa oscura a la izquierda con titulo y texto, boton + "Or call" pequeno a la derecha sobre una foto de proyecto (`lay.cta_photo`). Para sitios nuevos usar siempre bleed y elegir una buena foto de proyecto (o pedir una imagen si no hay).
- Variedad en sitios pendientes: `lay.marq` (ticker|split|pills|outline|index|none), `lay.strip` (bar|cards|dividers|tiles|pillrow) y `hero_slides` (3 fotos de proyecto con crossfade + Ken Burns en el hero de la home). Texturas `tex-*` visibles en secciones `dark`/`alt` y footer. About admite `link=(texto,url)` y `mascot`. No repetir el mismo estilo en sitios vecinos.
- Legacy: foto de la familia (de su sitio) en About Us, enlace de financiamiento (hfsfinancial) y 12 fotos de proyecto extra.
- **BIBLIOTECA DE IMAGENES IA** (`_library/`, indice en `_library/INDEX.md` y `catalog.json`; buscar con `python3 _build/lib_find.py <palabras> [--kind hero|texture|service-photo]`). REGLA: antes de pedirle al usuario imagenes nuevas para un sitio, buscar en la biblioteca (por oficio, tema, tono/color) y reutilizar; solo pedir lo que no exista. Toda imagen IA nueva que el usuario suba debe copiarse a la biblioteca con nombre `<oficio>__<tema>__<sitio>.webp` y registrarse en catalog.json/INDEX.md. Las fotos con personas solo sirven de hero oscuro de servicio. Los heroes/texturas llevan tono de marca: si el tono no coincide, reutilizarlos igual solo si el color dominante es parecido, o recolorear.
- **REGLA CRITICA (usuario, 13/12): la BIBLIOTECA (`_library/`) contiene SOLO imagenes creadas por el usuario con IA. NUNCA meter ahi fotos de clientes, de otros proyectos ni de otras personas, ni logos, ni fotos de equipo/familia.** Los SITIOS de propuesta SI usan el contenido del cliente (fotos de proyectos, logo, familia, equipo) para que el cliente se sienta identificado; eso no va a la biblioteca. Antes de copiar una imagen a `_library/`, confirmar que es IA hecha por el usuario.

## Lote 3 y estado al 14/12/2026 (traspaso)
**Pendientes publicados (`/pendientes/`): 15 sitios** = solis, alcantara, linares, jreyes, aroldos, legacy (lotes 1-2) + menjivars-painting, antonios-landscaping, mejias-construction, cesars-hardwood-floors, nelsons-hardscape-tree, alejandro-painting (lote 3) + **cesar-construction** (Framingham), **oscars-landscaping** (East Boston, (617) 460-6091, 36 Princeton St) y **aguilera-construction** (Chelsea/Boston, (857) 333-8377, sin direccion; 3 servicios, Masonry sin foto) construidos con fotos del cliente que el usuario aumento de resolucion (datos en `_build/data_lote3d.py`/`data_lote3e.py`).
**Fabrica lote 3:** `_build/lote3.py` (`build(spec)` + `write_theme`), datos en `_build/data_lote3a.py` (helper `sv(...)`), `3b`, `3c`, `3d`. Agregar el sitio en el `import` y en la lista `cos` de `build.py` (`__main__`). Tema generado `_build/theme_<key>.css`.
**Reglas nuevas (usuario):**
- Hero de home con color de marca FUERTE + textura (`bold=dict(c,em,tex)`), solo funciona con `hv` split/arch (clase `.hsplit`); `bg` no lo recibe.
- Ritmo de fondos: `rhythm()` en build.py (solo sitios con `lay.cta_photo`): nunca dos secciones vecinas con la misma familia de fondo, y UNA seccion "bold" de color de marca por pagina.
- Footer: logo SIN placa blanca (`footer_logo()` genera `img/logo-footer.png` transparente); el fondo del footer (`lay.footer_bg`, `footer_img`) debe ser distinto a los colores del logo.
- Calidad: contraste con `contrast.js` (0 fallos) antes de publicar. Push SIEMPRE a las dos ramas (ver arriba).
**Fotos del cliente de baja resolucion:** el usuario las aumenta de resolucion fuera de aqui. Flujo: yo bajo las fotos de los enlaces de Google Maps (`https://www.google.com/maps?ftid=<0x..:0x..>&hl=en` con Playwright; la URL lh3 de la foto con `=w3000-h3000-k-no` da el tamano original), las empaqueto en un zip en el scratchpad y las mando con SendUserFile; el usuario las devuelve mejoradas y las convierto a WEBP.
**cesar-construction:** tel (508) 400-3476, 54 Frederick St Framingham 01702, desde 2003, sitio viejo cesarconstructionservices.com (SPA JS). Heroes/texturas PROPIOS IA (14/12/2026): hero-about/projects/contact, tex-bluestone, tex-pavers, tex-granite; ya en `_library/`.
**Pendientes sin construir (11), esperan contenido de Google Business del usuario:** Bautista Masonry (Waltham, 99 Milton St, (781) 254-7046; solo 1 foto 3000x2250 mandada, faltan 8-12 mas + logo), Antonios Remodeling, Cesar's Construction SVS, A B Lemus, Lopez Brothers Flooring, Ventura & Sons, Aguilera Construction, Oscar's Landscaping, Mendez Contractor, Orlando's Painting, Moises Ramirez Landscaping.
**Preguntas abiertas:** telefono/direccion de Cesar's Hardwood (hoja dice Newton/Needham; sitio usa Lynn 43 Whiting St), servicios inventados de Alejandro, telefono Linares ((508) 290-5045 vs hoja 466-5528), `_library/` ¿se sirve publicamente?, revertir SeolvitWebPortfolio.

**Heroes/texturas PRESTADOS (cambiar cuando el usuario suba los suyos IA):** SOLO aguilera-construction usa aun los de Legacy/Mejia's (esperando sus 6 IA). Cesar Construction y Oscar's ya tienen los propios (Oscar's: heroes, tex-mulch, tex-bark; falta tex-turf, no requerido). Las ultimas 7 imagenes (Aguilera 6 + Oscar's pasto) llegaron inline en medio de un turno y NO se guardaron en disco: pedir al usuario reenviarlas. Los prompts (6 por sitio) ya se enviaron en el chat.
**Logos:** `python3 _build/logo_clean.py <entrada> <salida.png> [trim]` vuelve transparente el fondo blanco de un logo de cliente y lo recorta. Aguilera esta en FOOT_RECOLOR (negro del logo -> claro en el footer).
**Fotos de Maps:** foto mas grande con `<url lh3>=w3000-h3000-k-no`. Flujo con aumento: zip al usuario con SendUserFile, el devuelve `*-upscaled.zip`; prompt de aumento "natural" (sin subir saturacion/contraste) ya entregado.

## Estado 2026-12-14 (lote 4 y ajustes globales)
- Hub raiz = 10 sitios de Dani/Arnaldo; `pendientes/` = 23 sitios (cos[10:]). Nuevos: ventura-and-sons, moises-ramirez-landscaping, bautista-masonry, orlandos-painting, mendez-construction, ab-lemus-painting (Home Lemus Painting Inc), lopez-brothers-flooring, antonios-remodeling. Datos en `_build/data_lote4.py`.
- Maximo 8 servicios por sitio: agrupar (Lemus 12 -> 6, Antonios 22 -> 8).
- Variantes de hero en `build.py hero()`: split/angle/arch (solo 4 sitios), bg, half, mosaic, center. CSS en `_build/guard.css`.
- Fondos con color real: `build.py tex_alpha()` calcula por sitio la capa minima (bold/dark/alt) que mantiene contraste >=5.4 sobre la textura; bold usa tinte oscuro de la marca (o claro si el texto es oscuro). Reemplaza las capas fijas de 84-88%.
- Logos: `<site>/img/logo.png` (+ `logo-footer-src.png` si el cliente envio version para fondo oscuro). Sin logo -> wordmark de texto (`.wm` en guard.css).
- Fotos de Google Maps: el ID esta en el nombre del archivo (`imgi_NN_<ID>=w203...`); el original se baja con `https://lh3.googleusercontent.com/gps-cs-s/<ID>=w3000-h3000-k-no` (o `/p/`). Con el enlace Maps del negocio (`?ftid=`) se pueden bajar todas con Playwright. Fotos de webs de clientes (Bautista, jardines de Moises) solo existen a 600-800 px: no usar de hero.
- Regla: foto < 1400 px nunca en hero/carrusel; usar IA de la biblioteca. Hero/fondos IA ya instalados (lotes 4 y 5) en ventura, moises, bautista, orlandos, mendez, lemus, lopez, antonios-remodeling.
- Pendiente: ciudad e info de Antonios Remodeling (web inaccesible desde el contenedor: usar capturas del usuario); servicios inventados de Ventura, Moises, Orlando's, Mendez; direccion de Orlando's (31 Murray St sin confirmar).

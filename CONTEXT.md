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
| Premier Electric LLC (Oklahoma City) — cliente aparte, sitio nuevo de 7 páginas | LISTO (`premier-electric/`, logo/colores/fotos del cliente; reseñas y redes son placeholders) |
| Acevedos Masonry (Lowell) | acevedosmasonryco.com | PENDIENTE, el sitio no carga desde el entorno |
| Quinonez Landscaping (Worcester) | quinonezllc.com | PENDIENTE, no carga |
| Eduardo's Construction & Paving (Lynn) | eduardosconstructionandpaving.com | PENDIENTE, no carga |
| Ramirez Masonry (Lynn) | ramirezmasonrypro.com | PENDIENTE, 502 |
| Marin Home Pro (Framingham) | marinhomepro.com | PENDIENTE, Cloudflare 403 |
| Castro's Construction Masonry (Lowell) | castrosgeneralconstructioninc.com | PENDIENTE, "Website not found" |

Los datos de contacto y redes de cada uno están en la hoja (pedir el enlace a la usuaria).

## Estructura del repositorio (un solo repo, una carpeta por empresa)
- `index.html`: portada con tarjetas de las 9 propuestas (3 "Listo", 6 "Pendiente").
- `<empresa>/index.html` + `<empresa>/img/`: HTML/CSS/JS estático autocontenido, cada propuesta con su paleta y tipografía propias.
- Rama de trabajo: `claude/laughing-pascal-3bl0wj`. No crear PR salvo que la usuaria lo pida.
- Cada propuesta lleva una cinta "concept preview by SEOLVIT" y el formulario aún no envía nada.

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

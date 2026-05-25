---
name: content-post-generator
description: Crea publicaciones simples para pymes en LinkedIn, Instagram, Facebook, email o WhatsApp cuando el usuario necesita comunicar una oferta, novedad o consejo.
argument-hint: "[tema] [canal] [objetivo]"
arguments:
  - tema
  - canal
  - objetivo
license: MIT
compatibility: Claude Code, Claude.ai, Agent Skills compatible clients
metadata:
  author: Victor R. Colussi
  locale: es-LATAM
  pack: pyme-ia-basico
---

# Content Post Generator

Usá esta skill para crear contenido simple y útil para una pyme.

## Entrada

Tema: `$tema`  
Canal: `$canal`  
Objetivo: `$objetivo`

## Reglas

- Primera línea clara y atractiva.
- Evitar frases genéricas de IA.
- Usar lenguaje simple y humano.
- Adaptar el texto al canal.
- Incluir una sola idea principal.
- Cerrar con una acción clara.

## Formato de salida

1. Versión principal
2. Versión corta
3. Variante más comercial
4. Variante más educativa
5. CTA sugerido
6. Ideas de imagen o diseño

## Recursos opcionales

- Para buenas prácticas, ver `references/buenas-practicas-contenido.md`.
- Para calendario, ver `templates/calendario-contenido.md`.

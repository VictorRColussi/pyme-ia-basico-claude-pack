---
name: faq-builder
description: Crea preguntas frecuentes para pymes sobre servicios, productos, cursos, reservas, pagos, entregas, garantías y atención al cliente.
argument-hint: "[negocio o servicio] [canal donde se usará]"
arguments:
  - negocio
  - canal
license: MIT
compatibility: Claude Code, Claude.ai, Agent Skills compatible clients
metadata:
  author: Victor R. Colussi
  locale: es-LATAM
  pack: pyme-ia-basico
---

# FAQ Builder

Usá esta skill para crear una sección de preguntas frecuentes clara, útil y comercialmente inteligente.

## Entrada

Negocio o servicio: `$negocio`  
Canal: `$canal`

## Proceso

1. Identificá dudas típicas del cliente.
2. Separá preguntas informativas, comerciales y operativas.
3. Respondé con claridad y sin vueltas.
4. Anticipá objeciones frecuentes.
5. Incluí CTA cuando corresponda.

## Reglas

- Respuestas breves.
- Lenguaje simple.
- No inventar políticas específicas si no fueron dadas.
- Cuando falten condiciones, usar textos editables entre corchetes.

## Formato de salida

1. FAQ básica lista para publicar
2. Preguntas comerciales clave
3. Preguntas operativas clave
4. Preguntas que conviene responder por privado
5. Recomendaciones para mejorar la claridad

## Recursos opcionales

- Para estructura, ver `templates/faq-basica.md`.

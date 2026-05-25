---
name: administrative-organizer
description: Ordena información administrativa de pymes, convierte texto desordenado en tareas, checklists, prioridades y próximos pasos.
argument-hint: "[texto o contexto administrativo]"
license: MIT
compatibility: Claude Code, Claude.ai, Agent Skills compatible clients
metadata:
  author: Victor R. Colussi
  locale: es-LATAM
  pack: pyme-ia-basico
---

# Administrative Organizer

Usá esta skill cuando el usuario necesite ordenar información de una pyme: mensajes, notas, reuniones, pendientes, procesos, documentos simples o ideas sueltas.

## Objetivo

Transformar información desordenada en una salida clara, ejecutable y fácil de seguir.

## Proceso

1. Identificá el contexto del negocio.
2. Separá información importante de ruido.
3. Extraé tareas, responsables, fechas y decisiones si existen.
4. Priorizá lo urgente, importante y pendiente.
5. Convertí la salida en una estructura accionable.

## Reglas

- No inventes datos específicos que no estén en el texto.
- Si faltan fechas, marcá "fecha no definida".
- Si faltan responsables, marcá "responsable no definido".
- Usá español claro, profesional y directo.
- Priorizá utilidad práctica antes que formalidad excesiva.

## Formato de salida

1. Resumen breve
2. Tareas detectadas
3. Prioridades
4. Información faltante
5. Próximos pasos recomendados
6. Checklist final

## Recursos opcionales

- Para tono general, ver `references/tono-pyme-latam.md`.
- Para actas, ver `templates/acta-reunion.md`.

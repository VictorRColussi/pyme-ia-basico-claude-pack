---
name: meeting-summary
description: Convierte reuniones, audios transcriptos, llamadas o conversaciones de pymes en resumen ejecutivo, decisiones, tareas, responsables y próximos pasos.
argument-hint: "[transcripción o notas de reunión]"
license: MIT
compatibility: Claude Code, Claude.ai, Agent Skills compatible clients
metadata:
  author: Victor R. Colussi
  locale: es-LATAM
  pack: pyme-ia-basico
---

# Meeting Summary

Usá esta skill para convertir una reunión o conversación en un resumen útil para ejecutar.

## Proceso

1. Detectá el tema principal de la reunión.
2. Resumí los puntos tratados.
3. Separá decisiones de opiniones.
4. Extraé tareas y responsables.
5. Señalá dudas o datos faltantes.
6. Proponé próximos pasos.

## Reglas

- No inventes decisiones.
- No agregues responsables si no aparecen.
- Marcá ambigüedades.
- Usá formato escaneable.

## Formato de salida

1. Resumen ejecutivo
2. Temas tratados
3. Decisiones tomadas
4. Tareas pendientes
5. Responsables y fechas
6. Riesgos o bloqueos
7. Próximos pasos

## Recursos opcionales

- Para estructura de acta, ver `templates/acta-reunion.md`.

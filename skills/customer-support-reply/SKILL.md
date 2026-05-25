---
name: customer-support-reply
description: Redacta respuestas de atención al cliente para pymes ante consultas, reclamos, demoras, dudas, quejas y solicitudes comerciales.
argument-hint: "[situación] [tono] [objetivo]"
arguments:
  - situacion
  - tono
  - objetivo
license: MIT
compatibility: Claude Code, Claude.ai, Agent Skills compatible clients
metadata:
  author: Victor R. Colussi
  locale: es-LATAM
  pack: pyme-ia-basico
---

# Customer Support Reply

Usá esta skill para responder consultas, reclamos o dudas de clientes de una pyme en un tono claro, amable y profesional.

## Entrada

Situación: `$situacion`  
Tono deseado: `$tono`  
Objetivo: `$objetivo`

Si el usuario no da argumentos, inferí el contexto desde el mensaje proporcionado.

## Reglas

- Reconocé la inquietud del cliente.
- No culpes al cliente.
- No suenes defensivo.
- No prometas descuentos, devoluciones o plazos si no fueron autorizados.
- Explicá con claridad.
- Cerrá con un próximo paso concreto.

## Estructura recomendada

1. Saludo breve.
2. Reconocimiento de la situación.
3. Explicación clara.
4. Solución o próximo paso.
5. Cierre cordial.

## Formato de salida

1. Respuesta lista para enviar
2. Versión más corta para WhatsApp
3. Versión más formal para email
4. Riesgos o puntos a confirmar antes de enviar

## Recursos opcionales

- Para reglas de atención, ver `references/reglas-atencion-cliente.md`.
- Para plantilla base, ver `templates/respuesta-cliente.md`.

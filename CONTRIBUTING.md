# Cómo contribuir

Gracias por querer mejorar este pack.

## Reglas para nuevas skills

- Usar carpeta en kebab-case: `mi-nueva-skill/`.
- El archivo principal debe llamarse exactamente `SKILL.md`.
- El frontmatter debe tener `name` y `description`.
- El `name` debe coincidir con la carpeta.
- La descripción debe explicar cuándo usar la skill.
- Mantener el cuerpo claro y accionable.
- No incluir datos sensibles.
- No agregar herramientas innecesarias.

## Reglas para nuevos agentes

- Guardar en `agents/<nombre>.md`.
- Usar `name` en kebab-case.
- Definir claramente el rol, límites y formato de salida.
- Limitar herramientas a `Read`, `Grep` y `Glob` salvo justificación.

## Validación

Antes de enviar cambios:

```bash
python scripts/validate_structure.py
```

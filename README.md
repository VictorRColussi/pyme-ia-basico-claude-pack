# PyME IA Básico — Pack gratuito de Skills y Agentes para Claude

Pack profesional, gratuito y en español latino para que una pyme empiece a usar IA en tareas reales: administración, atención al cliente y contenido simple.

Este repositorio está pensado para publicarse en GitHub como un recurso abierto. Incluye:

- Skills compatibles con Claude Code y razonablemente portables al estándar Agent Skills.
- Subagents para Claude Code.
- Plugin manifest para instalación profesional.
- Plantillas, referencias, ejemplos y scripts de validación.
- Documentación clara para usuarios no técnicos.

> Autor sugerido: Victor R. Colussi  
> Sitio sugerido: https://victorcolussi.com  
> Licencia: MIT

---

## Qué problema resuelve

Muchas pymes quieren usar IA, pero no saben por dónde empezar. Este pack convierte usos típicos de IA en asistentes reutilizables:

1. Ordenar información administrativa.
2. Responder mejor a clientes.
3. Crear contenido simple para redes, email y WhatsApp.
4. Resumir reuniones.
5. Crear preguntas frecuentes.
6. Mejorar mensajes antes de enviarlos.

No es un pack para “jugar con prompts”. Es una estructura lista para usar, adaptar y ampliar.

---

## Estructura del repositorio

```text
pyme-ia-basico-claude-pack/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── SECURITY.md
├── CONTRIBUTING.md
├── .gitignore
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── skills/
│   ├── administrative-organizer/
│   │   └── SKILL.md
│   ├── customer-support-reply/
│   │   └── SKILL.md
│   ├── content-post-generator/
│   │   └── SKILL.md
│   ├── meeting-summary/
│   │   └── SKILL.md
│   ├── faq-builder/
│   │   └── SKILL.md
│   └── whatsapp-reply-improver/
│       └── SKILL.md
├── agents/
│   ├── pyme-admin-assistant.md
│   ├── pyme-support-assistant.md
│   └── pyme-content-assistant.md
├── templates/
│   ├── acta-reunion.md
│   ├── faq-basica.md
│   ├── respuesta-cliente.md
│   └── calendario-contenido.md
├── references/
│   ├── tono-pyme-latam.md
│   ├── reglas-atencion-cliente.md
│   └── buenas-practicas-contenido.md
├── examples/
│   ├── prompts-de-uso.md
│   └── casos-por-rubro.md
└── scripts/
    └── validate_structure.py
```

---

## Instalación recomendada en Claude Code

Cuando publiques este repositorio en GitHub, el usuario podrá instalarlo como plugin usando Claude Code.

Ejemplo, reemplazando `TU-USUARIO` y `TU-REPO`:

```bash
claude plugin marketplace add TU-USUARIO/TU-REPO
claude plugin install pyme-ia-basico@pyme-ia-basico-marketplace
```

También puede hacerse dentro de Claude Code:

```text
/plugin marketplace add TU-USUARIO/TU-REPO
/plugin install pyme-ia-basico@pyme-ia-basico-marketplace
```

---

## Instalación manual de skills

Copiar las skills a la carpeta personal de Claude:

```bash
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/
```

O sólo una skill específica:

```bash
cp -r skills/customer-support-reply ~/.claude/skills/
```

---

## Instalación manual de agents

```bash
mkdir -p ~/.claude/agents
cp agents/*.md ~/.claude/agents/
```

Para un proyecto específico:

```bash
mkdir -p .claude/agents
cp agents/*.md .claude/agents/
```

---

## Skills incluidas

| Skill | Para qué sirve |
|---|---|
| `administrative-organizer` | Ordenar información desordenada, crear tareas, checklists y próximos pasos. |
| `customer-support-reply` | Redactar respuestas profesionales a consultas, reclamos y dudas de clientes. |
| `content-post-generator` | Crear posteos simples para LinkedIn, Instagram, Facebook, email o WhatsApp. |
| `meeting-summary` | Convertir una reunión o conversación en resumen, decisiones y tareas. |
| `faq-builder` | Crear una sección de preguntas frecuentes para una pyme. |
| `whatsapp-reply-improver` | Mejorar mensajes de WhatsApp para que suenen claros, humanos y comerciales. |

---

## Agents incluidos

| Agent | Rol |
|---|---|
| `pyme-admin-assistant` | Organizador administrativo para tareas, reuniones, listas y documentos. |
| `pyme-support-assistant` | Asistente de atención al cliente para respuestas, reclamos y FAQs. |
| `pyme-content-assistant` | Asistente de contenido para posteos simples y comunicación comercial. |

---

## Ejemplos rápidos de uso

```text
Usá la skill administrative-organizer para convertir este texto en tareas y próximos pasos: [pegar texto]
```

```text
/customer-support-reply "cliente molesto por demora" "tono amable" "explicar sin prometer descuento"
```

```text
/content-post-generator "curso de Excel para pymes" "conseguir consultas por WhatsApp"
```

```text
@pyme-support-assistant ayudame a responder este reclamo sin sonar defensivo.
```

---

## Validación local

```bash
python scripts/validate_structure.py
```

El script revisa que:

- cada skill tenga `SKILL.md` en mayúsculas;
- las carpetas usen kebab-case;
- el frontmatter tenga `name` y `description`;
- el `name` coincida con la carpeta;
- existan archivos clave del repositorio.

---

## Cómo subirlo a GitHub

Desde la carpeta del proyecto:

```bash
git init
git add .
git commit -m "Initial release: PyME IA Básico Claude Pack"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/pyme-ia-basico-claude-pack.git
git push -u origin main
```

Después, crear un release:

```bash
git tag v1.0.0
git push origin v1.0.0
```

---

## Roadmap sugerido

- `v1.0.0`: Pack básico estable.
- `v1.1.0`: Más ejemplos por rubro.
- `v1.2.0`: ZIPs individuales para Claude.ai.
- `v2.0.0`: Pack intermedio comercial con ventas, marketing y propuestas.

---

## Aviso importante

Este pack no reemplaza criterio profesional, asesoramiento legal, contable, médico ni financiero. Está diseñado para mejorar productividad, comunicación y organización en tareas generales de pymes.

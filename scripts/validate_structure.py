#!/usr/bin/env python3
"""Validación básica de estructura para packs de Claude Skills y Agents."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "SECURITY.md",
    ".claude-plugin/plugin.json",
]
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

errors = []

for rel in REQUIRED:
    if not (ROOT / rel).exists():
        errors.append(f"Falta archivo requerido: {rel}")

skills_dir = ROOT / "skills"
if not skills_dir.exists():
    errors.append("Falta carpeta skills/")
else:
    for skill in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        if not KEBAB.match(skill.name):
            errors.append(f"Nombre de skill no kebab-case: {skill.name}")
        skill_md = skill / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"Falta SKILL.md en {skill}")
            continue
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---"):
            errors.append(f"Frontmatter YAML faltante en {skill_md}")
            continue
        if f"name: {skill.name}" not in text:
            errors.append(f"El name no coincide con la carpeta en {skill_md}")
        if "description:" not in text:
            errors.append(f"Falta description en {skill_md}")

agents_dir = ROOT / "agents"
if not agents_dir.exists():
    errors.append("Falta carpeta agents/")
else:
    for agent in sorted(agents_dir.glob("*.md")):
        text = agent.read_text(encoding="utf-8")
        if not text.startswith("---"):
            errors.append(f"Frontmatter YAML faltante en {agent}")
        if "name:" not in text or "description:" not in text:
            errors.append(f"Falta name o description en {agent}")

if errors:
    print("❌ Validación fallida:\n")
    for e in errors:
        print(f"- {e}")
    sys.exit(1)

print("✅ Estructura válida. El pack está listo para publicar.")

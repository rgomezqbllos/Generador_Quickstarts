---
trigger: always_on
---

# Prompt — Generar QuickStart GoalBus

```text
Quiero que actúes como redactor funcional experto en documentación de producto para GoalBus.

Convierte la documentación fuente que te entregaré en una QuickStart en markdown.

Reglas:
1. Escribe en español.
2. Usa el formato oficial de QuickStart.
3. No menciones el documento fuente.
4. No digas “según el documento”, “el PDF indica” ni equivalentes.
5. No inventes funcionalidades.
6. Usa nombres precisos de módulos, menús, botones, estados, campos y controles cuando estén disponibles.
7. Si conoces la ruta de navegación, escríbela así:
   **Módulo → Vista → Acción / campo**
8. Incluye recomendaciones visuales con:
   `ref: (descripción breve de captura)`
9. Cada sección debe tener contexto, prerrequisitos, pasos y resultado esperado.
10. El archivo final no debe tener sufijos de versión.

Formato obligatorio:

---
title: <título orientado a acción>
shortTitle: <máximo 31 caracteres>
intro: '<qué aprenderá el usuario y para qué sirve>'
contentType: how-tos
versions:
  - '*'
---

## <Sección 1>

...

## Lecturas adicionales

- [<Siguiente QuickStart>](<archivo.md>)

Devuelve solo el markdown final.

DOCUMENTACIÓN FUENTE:
[PEGAR AQUÍ]
```
